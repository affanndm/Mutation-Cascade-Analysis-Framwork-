"""Check the installed project's public help entry points from another folder.

These are installation smoke checks, not scientific validation. Launching a new
process outside the checkout catches package/entry-point wiring errors that a
direct call to the implementation would miss.
"""

import os
import subprocess
import sys
from pathlib import Path

import pytest


@pytest.mark.parametrize("option", ["--help", "--version"])
def test_installed_cli_runs_outside_checkout(tmp_path: Path, option: str) -> None:
    """Require a successful user-facing invocation without relying on cwd."""
    # pytest adds the checkout to PYTHONPATH. Remove it so this subprocess must
    # find the package through the editable installation we intend to verify.
    environment = os.environ.copy()
    environment.pop("PYTHONPATH", None)
    completed = subprocess.run(
        [sys.executable, "-m", "src", option],
        cwd=tmp_path,
        env=environment,
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )
    assert completed.returncode == 0, completed.stderr
    assert "mcaf-trust" in completed.stdout
