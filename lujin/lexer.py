"""Lujin lexer (v0.1): turns source text into tokens, with line and column."""

from dataclasses import dataclass

KEYWORDS = {
    "print", "let", "const",
    "if", "else",
    "loop", "in", "break", "continue", "stop",
    "fn", "return",
    "true", "false", "none",
    "and", "or", "not",
}

# Reserved for later versions: using them as names is an error.
RESERVED = {
    "struct", "enum", "match", "import", "export", "module",
    "try", "catch", "fail", "finally",
    "async", "await",
    "screen", "component", "route", "model", "server",
}

# Longest first, so "==" is matched before "=".
OPERATORS = [
    "==", "!=", "<=", ">=", "..",
    "+", "-", "*", "/", "=", "<", ">",
    "(", ")", "{", "}", ",", ":",
]

ESCAPES = {"n": "\n", "t": "\t", '"': '"', "\\": "\\"}


class LujinError(Exception):
    def __init__(self, message, line, col):
        super().__init__(f"line {line}, col {col}: {message}")
        self.line = line
        self.col = col


@dataclass
class Token:
    type: str    # KEYWORD, IDENT, NUMBER, STRING, OP, NEWLINE, EOF
    value: object
    line: int
    col: int

    def __repr__(self):
        return f"{self.type}({self.value!r}) @{self.line}:{self.col}"


def tokenize(source):
    tokens = []
    i, line, col = 0, 1, 1
    n = len(source)

    def advance(count=1):
        nonlocal i, line, col
        for _ in range(count):
            if source[i] == "\n":
                line += 1
                col = 1
            else:
                col += 1
            i += 1

    while i < n:
        ch = source[i]

        # whitespace (not newlines)
        if ch in " \t\r":
            advance()
            continue

        # newline ends a statement
        if ch == "\n":
            tokens.append(Token("NEWLINE", "\\n", line, col))
            advance()
            continue

        # comment: // to end of line
        if source.startswith("//", i):
            while i < n and source[i] != "\n":
                advance()
            continue

        # string: double quotes only, single quotes are normal characters
        if ch == '"':
            start_line, start_col = line, col
            advance()  # opening quote
            chars = []
            while True:
                if i >= n or source[i] == "\n":
                    raise LujinError("unterminated string", start_line, start_col)
                c = source[i]
                if c == '"':
                    advance()
                    break
                if c == "\\":
                    if i + 1 >= n or source[i + 1] not in ESCAPES:
                        raise LujinError("unknown escape sequence", line, col)
                    chars.append(ESCAPES[source[i + 1]])
                    advance(2)
                    continue
                chars.append(c)
                advance()
            tokens.append(Token("STRING", "".join(chars), start_line, start_col))
            continue

        # number: 12 or 12.5 (but "1..5" is a range, not a decimal)
        if ch.isdigit():
            start_line, start_col = line, col
            start = i
            while i < n and source[i].isdigit():
                advance()
            if (i + 1 < n and source[i] == "." and source[i + 1].isdigit()):
                advance()
                while i < n and source[i].isdigit():
                    advance()
            text = source[start:i]
            value = float(text) if "." in text else int(text)
            tokens.append(Token("NUMBER", value, start_line, start_col))
            continue

        # identifier or keyword
        if ch.isalpha() or ch == "_":
            start_line, start_col = line, col
            start = i
            while i < n and (source[i].isalnum() or source[i] == "_"):
                advance()
            word = source[start:i]
            if word in KEYWORDS:
                tokens.append(Token("KEYWORD", word, start_line, start_col))
            elif word in RESERVED:
                raise LujinError(f"'{word}' is reserved for a future version", start_line, start_col)
            else:
                tokens.append(Token("IDENT", word, start_line, start_col))
            continue

        # operators and punctuation
        for op in OPERATORS:
            if source.startswith(op, i):
                tokens.append(Token("OP", op, line, col))
                advance(len(op))
                break
        else:
            raise LujinError(f"unexpected character {ch!r}", line, col)

    tokens.append(Token("EOF", None, line, col))
    return tokens


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8") as f:
            code = f.read()
    else:
        code = (
            'let name = "Riv"\n'
            "let year = 2026  // a comment\n"
            "print \"hi, 'Rashika'\"\n"
            "print year + 1\n"
        )
    try:
        for tok in tokenize(code):
            print(tok)
    except LujinError as e:
        print("Error:", e)