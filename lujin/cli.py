"""Command-line entry point: run a .lujin file."""

import sys

from .errors import LujinError
from .interpreter import Interpreter
from .parser import parse


def run_file(path):
    try:
        with open(path, encoding="utf-8") as f:
            source = f.read()
    except OSError:
        print(f"Error: cannot open file '{path}'")
        return 1
    try:
        Interpreter().run(parse(source))
    except LujinError as e:
        print(f"Error: {e}")
        return 1
    return 0


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1:
        print("Usage: python -m lujin.cli <file.lujin>")
        return 1
    return run_file(argv[0])


if __name__ == "__main__":
    sys.exit(main())