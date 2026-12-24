"""Errors shared by every stage of Lujin."""


class LujinError(Exception):

    def __init__(
        self,
        message,
        line,
        col,
        category="Lujin Error"
    ):
        self.message = message
        self.line = line
        self.col = col
        self.category = category

        super().__init__(
            f"line {line}, col {col}: {message}"
        )


class LujinLexicalError(LujinError):

    def __init__(self, message, line, col):
        super().__init__(
            message,
            line,
            col,
            "Lexical Error"
        )


class LujinSyntaxError(LujinError):

    def __init__(self, message, line, col):
        super().__init__(
            message,
            line,
            col,
            "Syntax Error"
        )


class LujinRuntimeError(LujinError):

    def __init__(self, message, line, col):
        super().__init__(
            message,
            line,
            col,
            "Runtime Error"
        )