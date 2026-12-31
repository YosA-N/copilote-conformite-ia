"""Launch the local web page of the compliance copilot (FastAPI + uvicorn, optional dependency [web]).

Usage, from the root of the repository:
    .venv\\Scripts\\python -m pip install -e .[web]
    .venv\\Scripts\\python scripts\\app.py

The server listens only on this computer (127.0.0.1 by default) and refuses any network-visible address.
"""

from __future__ import annotations

import argparse
import sys
import threading
import webbrowser


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Ouvre la page web locale du copilote de conformité (RGPD et AI Act).")
    parser.add_argument("--host", default="127.0.0.1", help="Adresse locale seulement (127.0.0.1 ou localhost).")
    parser.add_argument("--port", type=int, default=8000, help="Port local (8000 par défaut).")
    parser.add_argument("--no-browser", action="store_true", help="Ne pas ouvrir automatiquement le navigateur.")
    args = parser.parse_args(argv)

    try:
        import uvicorn
        from compliance_copilot.server import create_app, ensure_local_bind
    except ImportError as error:
        print(
            "Les dépendances de la page web ne sont pas installées.\n"
            "Installez-les depuis la racine du projet :\n"
            "  .venv\\Scripts\\python -m pip install -e .[web]",
            file=sys.stderr,
        )
        return 1 if error else 1

    try:
        host = ensure_local_bind(args.host)
    except ValueError as error:
        print(f"Page arrêtée par sécurité : {error}", file=sys.stderr)
        return 2

    url = f"http://{host}:{args.port}"
    print(f"Copilote de conformité (visible sur cet ordinateur seulement) : {url}")
    print("Appuyez sur Ctrl+C pour arrêter la page.")

    if not args.no_browser:
        threading.Timer(0.8, webbrowser.open, args=(url,)).start()

    uvicorn.run(create_app(), host=host, port=args.port, log_level="warning")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
