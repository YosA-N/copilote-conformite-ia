"""Show the passages of the corpus closest to a question (no answer is generated yet).

Run scripts/build_index.py first.

Usage, from the repository root:
    .venv\\Scripts\\python scripts\\search.py "Dois-je désigner un DPO ?" [-k 5]
"""

import argparse
import sys

from compliance_copilot.cli import run
from compliance_copilot.config import INDEX_DIR, load_settings
from compliance_copilot.embeddings import EmbeddingError, make_embedder
from compliance_copilot.index import IndexNotReadyError, SearchResult, search
from compliance_copilot.llm import LLMError, make_chat_model
from compliance_copilot.privacy import PersonalDataError
from compliance_copilot.rerank import RerankerError, make_reranker, resolve_search
from compliance_copilot.rewrite import rewrite_terms

EXCERPT_CHARS = 160


def describe(result: SearchResult) -> str:
    """'RGPD, article 37 : Désignation du délégué…' or 'AI Act, annexe III, point 4 : …'."""
    meta = result.metadata
    kind = "article" if meta["unit_type"] == "article" else "annexe"
    part = f", {meta['part']}" if meta.get("part") else ""
    return f"{meta['regulation']}, {kind} {meta['number']}{part} : {meta['title']}"


def excerpt(result: SearchResult) -> str:
    """Beginning of the passage, without the header line that every chunk starts with."""
    body = result.text.split("\n\n", 1)[-1].replace("\n", " ")
    return body if len(body) <= EXCERPT_CHARS else body[:EXCERPT_CHARS].rsplit(" ", 1)[0] + " …"


def main() -> int:
    parser = argparse.ArgumentParser(description="Cherche les passages les plus proches d'une question.")
    parser.add_argument("question", nargs="+", help="la question, de préférence entre guillemets")
    parser.add_argument("-k", type=int, help="nombre de passages à afficher (par défaut : SEARCH_K du .env)")
    args = parser.parse_args()
    question = " ".join(args.question)

    settings, notice = resolve_search(load_settings())
    if notice:
        print(f"[INFO] {notice}\n")
    embedder = make_embedder(settings, settings.query_embedding_device)
    try:
        terms = rewrite_terms(question, make_chat_model(settings)) if settings.search_rewrite else None
        if terms is not None:
            print(f"Reformulation de la question : {' ; '.join(terms) or '(aucun terme retenu)'}\n")
        results = search(
            question, INDEX_DIR, embedder, k=args.k or settings.search_k, mode=settings.search_mode, lexicon=settings.search_lexicon,
            max_per_article=settings.search_max_per_article, first_paragraph=settings.search_first_paragraph,
            reranker=make_reranker(settings), rerank_candidates=settings.search_rerank_candidates, extra_terms=terms,
        )
    except PersonalDataError as refusal:  # raised before the question is sent to another computer
        print(f"[REFUS] {refusal}")
        return 2
    except (IndexNotReadyError, EmbeddingError, RerankerError, LLMError) as error:
        print(f"[ERREUR] {error}")
        return 1

    print(f"Question : {question}\n")
    for result in results:
        print(f"{result.rank}. score {result.score:.3f} — {describe(result)}")
        print(f"   {result.metadata['source_url']}")
        print(f"   « {excerpt(result)} »\n")
    return 0


if __name__ == "__main__":
    sys.exit(run(main))
