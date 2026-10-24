"""Provide the project's foundation help command without running any analysis.

Scientific commands will be introduced only at their authorized research stages.
Keeping this entry point free of scientific imports also makes help usable while
diagnosing an installation or before any datasets have been downloaded.
"""

from __future__ import annotations

import argparse
from collections.abc import Sequence


def main(argv: Sequence[str] | None = None) -> int:
    """Print supported options; never infer an analysis from an empty command."""
    parser = argparse.ArgumentParser(
        prog="mcaf-trust",
        description="MCAF-Trust research scaffold: environment and input auditing.",
        epilog="Scientific pipeline commands are not implemented; no research gate has passed.",
    )
    parser.add_argument("--version", action="version", version="%(prog)s 0.0.0")
    parser.parse_args(argv)
    # With no options, displaying help is a useful and reversible default.
    parser.print_help()
    return 0
