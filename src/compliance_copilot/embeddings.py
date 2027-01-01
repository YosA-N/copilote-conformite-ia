"""Turn texts into vectors (embeddings), behind one small interface.

The model is chosen in .env (EMBEDDING_MODEL). OllamaEmbedder is the only implementation for
now; another backend only needs a `model` name and an `embed()` method (see Embedder).
"""

import http.client
import json
import urllib.error
import urllib.parse
import urllib.request
from typing import Protocol

from compliance_copilot.config import DEVICES, Settings
from compliance_copilot.net import on_this_computer, open_url, web_address



class Embedder(Protocol):
    model: str
    remote: bool  # False only if the texts stay on this computer: index.search checks the question otherwise

    def embed(self, texts: list[str]) -> list[list[float]]:
        """Return one vector per text, in the same order."""
        ...


class EmbeddingError(RuntimeError):
    """An embedding request failed; the message can be shown to the user as is."""


class OllamaEmbedder:
    """Embeddings computed by the local Ollama server (POST /api/embed), sent in batches."""

    def __init__(self, base_url: str, model: str, device: str = "gpu", batch_size: int = 16, timeout: float = 600):
        if device not in DEVICES:
            raise ValueError(f"device doit valoir {' ou '.join(DEVICES)}, pas {device!r}")
        self.base_url = base_url.rstrip("/")
        # Ollama on another computer: the question leaves this one, so index.search checks it first (privacy.py)
        self.remote = not on_this_computer(self.base_url)
        self.provider = f"Ollama ({urllib.parse.urlparse(self.base_url).hostname})" if self.remote else "Ollama"
        self.model = model
        self.device = device
        self.batch_size = batch_size
        self.timeout = timeout

    def _request_body(self, texts: list[str]) -> dict:
        body = {"model": self.model, "input": texts, "truncate": False}  # fail rather than cut a long text
        if self.device == "cpu":
            body["options"] = {"num_gpu": 0}  # no layer on the graphics card
        return body

    def _post(self, texts: list[str]) -> list[list[float]]:
        if not web_address(self.base_url):
            raise EmbeddingError(f"Adresse d'Ollama refusée : {self.base_url}. Corrigez OLLAMA_BASE_URL dans le fichier .env "
                                 "(par défaut : http://localhost:11434).")
        request = urllib.request.Request(
            f"{self.base_url}/api/embed",
            data=json.dumps(self._request_body(texts)).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        try:
            with open_url(request, timeout=self.timeout) as response:
                vectors = json.load(response)["embeddings"]
            if not isinstance(vectors, list):
                raise TypeError("embeddings is not a list")
        except urllib.error.HTTPError as error:
            detail = error.read().decode("utf-8", errors="replace")
            hint = f" Avez-vous lancé « ollama pull {self.model} » ?" if "not found" in detail else ""
            raise EmbeddingError(f"Ollama a refusé la demande (HTTP {error.code}) : {detail}.{hint}") from error
        except (OSError, http.client.HTTPException) as error:
            raise EmbeddingError(f"Ollama ne répond pas sur {self.base_url} ({error}). Lancez l'application Ollama.") from error
        except (ValueError, KeyError, TypeError) as error:
            raise EmbeddingError(f"Ollama a envoyé une réponse illisible sur {self.base_url} : un autre programme utilise "
                                 "peut-être cette adresse.") from error
        if len(vectors) != len(texts):
            raise EmbeddingError(f"Ollama a renvoyé {len(vectors)} vecteurs pour {len(texts)} textes.")
        return vectors

    def embed(self, texts: list[str]) -> list[list[float]]:
        vectors = []
        for start in range(0, len(texts), self.batch_size):
            vectors.extend(self._post(texts[start : start + self.batch_size]))
        return vectors


def make_embedder(settings: Settings, device: str) -> OllamaEmbedder:
    """The embedder configured in .env; device is "gpu" or "cpu"."""
    return OllamaEmbedder(settings.ollama_base_url, settings.embedding_model, device)
