"""Errors shared by every stage of Lujin (lexer, parser, interpreter)."""


class LujinError(Exception):
    def __init__(self, message, line, col):
        super().__init__(f"line {line}, col {col}: {message}")
        self.line = line
        self.col = col