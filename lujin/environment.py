from .errors import LujinError


class Environment:

    def __init__(self):
        self.values = {}

    def define(self, name, value):
        self.values[name] = value

    def get(self, name, line, col):

        if name not in self.values:
            raise LujinError(
                f"Undefined variable '{name}'",
                line,
                col
            )

        return self.values[name]