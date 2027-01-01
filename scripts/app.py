"""Launch the local web page of the compliance copilot (FastAPI + uvicorn, optional dependency [web]).

Usage, from the root of the repository:
    .venv\\Scripts\\python -m pip install -e .[web]
    .venv\\Scripts\\python scripts\\app.py

The server listens only on this computer (127.0.0.1 by default) and refuses any network-visible address.
"""

from __future__ import annotations

import argparse
import os
import socket
import sys
import threading
import webbrowser
from pathlib import Path

WEB_LIBRARIES = {"uvicorn", "fastapi", "starlette", "pydantic", "anyio"}


def port_is_free(host: str, port: int) -> bool:
    """False when another program listens there. Like uvicorn, SO_REUSEADDR is set outside Windows: without it, Linux keeps the
    port of a page closed a few seconds ago; on Windows the same option would share the port with the other program."""
    family = socket.AF_INET6 if ":" in host else socket.AF_INET
    with socket.socket(family, socket.SOCK_STREAM) as probe:
        if os.name != "nt":
            probe.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try:
            probe.bind((host, port))
        except OSError:
            return False
    return True


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Ouvre la page web locale du copilote de conformité (RGPD et AI Act).")
    parser.add_argument("--host", default="127.0.0.1", help="Adresse locale seulement (127.0.0.1 ou localhost).")
    parser.add_argument("--port", type=int, default=8000, help="Port local (8000 par défaut).")
    parser.add_argument("--no-browser", action="store_true", help="Ne pas ouvrir automatiquement le navigateur.")
    args = parser.parse_args(argv)

    # The page of this folder with the code of this folder: in a copy of the project (worktree), the shared .venv would load
    # the code of the main folder.
    source = str(Path(__file__).resolve().parents[1] / "src")
    if source not in sys.path:
        sys.path.insert(0, source)
    try:
        import uvicorn
        from compliance_copilot.server import create_app, ensure_local_bind
    except ModuleNotFoundError as error:
        if error.name not in WEB_LIBRARIES:
            raise  # another problem: the real message is more useful than a wrong advice
        print(
            f"Il manque une bibliothèque de la page web ({error.name}).\n"
            "Installez-les depuis la racine du projet :\n"
            "  .venv\\Scripts\\python -m pip install -e .[web]",
            file=sys.stderr,
        )
        return 1

    try:
        host = ensure_local_bind(args.host)
    except ValueError as error:
        print(f"Page arrêtée par sécurité : {error}", file=sys.stderr)
        return 2

    if not 1 <= args.port <= 65535:
        print(f"Le port {args.port} n'existe pas : choisissez un nombre entre 1 et 65535, par exemple --port 8000.", file=sys.stderr)
        return 2
    if host == "localhost":
        host = "127.0.0.1"  # one address only: the one that is checked, shown and opened

    url = f"http://{f'[{host}]' if ':' in host else host}:{args.port}"
    if not port_is_free(host, args.port):
        print(
            f"Le port {args.port} est déjà utilisé : la page est peut-être déjà ouverte ({url}).\n"
            f"Arrêtez-la avec Ctrl+C dans son terminal, ou choisissez un autre port : --port {args.port + 1 if args.port < 65535 else 8000}",
            file=sys.stderr,
        )
        return 3
    print(f"Copilote de conformité (visible sur cet ordinateur seulement) : {url}")
    print("Appuyez sur Ctrl+C pour arrêter la page.")

    opening = threading.Timer(0.8, webbrowser.open, args=(url,))
    opening.daemon = True
    if not args.no_browser:
        opening.start()
    try:
        uvicorn.run(create_app(), host=host, port=args.port, log_level="warning")
    finally:
        opening.cancel()  # the server stopped before the browser was opened: nothing to show
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
