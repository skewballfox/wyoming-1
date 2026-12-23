"""Test that generated code is up to date with the protocol spec."""

import subprocess
import sys
from pathlib import Path

import pytest

_GENERATE = Path(__file__).parent.parent / "script" / "generate"


def test_code_matches_spec() -> None:
    # Only needed for development
    pytest.importorskip("black")
    pytest.importorskip("yaml")

    result = subprocess.run(
        [sys.executable, str(_GENERATE), "--check"],
        check=False,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr
