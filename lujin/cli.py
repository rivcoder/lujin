"""Command-line entry point: run a .lujin file, or start the REPL."""

import sys

from .errors import LujinError
from .interpreter import Interpreter
from .lexer import tokenize
from .parser import parse

VERSION = "0.1"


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


def needs_more_input(source):
    """True when there are more '{' than '}' (a block is still open)."""
    try:
        tokens = tokenize(source)
    except LujinError:
        return False  # let the real error show up when the line is run
    opened = sum(1 for t in tokens if t.type == "OP" and t.value == "{")
    closed = sum(1 for t in tokens if t.type == "OP" and t.value == "}")
    return opened > closed


def repl():
    print(f"Lujin {VERSION}. Type 'exit' to quit.")
    interpreter = Interpreter()
    while True:
        try:
            source = input("lujin> ")
            if source.strip() in ("exit", "quit"):
                return 0
            if source.strip() == "":
                continue
            # keep reading lines while a { block is still open
            while needs_more_input(source):
                source += "\n" + input("...    ")
        except EOFError:  # Ctrl+Z then Enter on Windows, Ctrl+D elsewhere
            print()
            return 0
        except KeyboardInterrupt:  # Ctrl+C cancels the current line
            print()
            continue
        try:
            interpreter.run(parse(source))
        except LujinError as e:
            print(f"Error: {e}")


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) == 0:
        return repl()
    if len(argv) == 1:
        return run_file(argv[0])
    print("Usage: python -m lujin.cli [file.lujin]")
    return 1


if __name__ == "__main__":
    sys.exit(main())