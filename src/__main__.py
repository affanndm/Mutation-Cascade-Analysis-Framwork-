"""Run the foundation CLI with ``python -m src``; no scientific work runs here."""

from .cli import main


if __name__ == "__main__":
    raise SystemExit(main())
