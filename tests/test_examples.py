import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
EXAMPLES = ROOT / "examples"

# Every examples/NAME.lujin that has an expected-output file NAME.out
CASES = sorted(p for p in EXAMPLES.glob("*.lujin") if p.with_suffix(".out").exists())


def run_program(path):
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    return subprocess.run(
        [sys.executable, "-m", "lujin.cli", str(path)],
        capture_output=True,
        encoding="utf-8",
        env=env,
        cwd=ROOT,
    )


@pytest.mark.parametrize("program", CASES, ids=lambda p: p.stem)
def test_example_program(program):
    expected = program.with_suffix(".out").read_text(encoding="utf-8")
    assert run_program(program).stdout == expected


@pytest.mark.xfail(reason="v0.1 'done when': 20 sample programs must run")
def test_twenty_programs_run():
    assert len(CASES) >= 20