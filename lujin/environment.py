from .errors import LujinError


class Environment:

    def __init__(self):
        self.values = {}
        self.constants = set()

    def define(self, name, value, line=0, col=0):
        # A constant can never be changed or declared again
        if name in self.constants:
            raise LujinError(
                f"Cannot change constant '{name}'",
                line,
                col
            )

        self.values[name] = value

    def define_constant(self, name, value, line=0, col=0):
        self.define(name, value, line, col)
        self.constants.add(name)

    def get(self, name, line, col):

        if name not in self.values:
            raise LujinError(
                f"Undefined variable '{name}'",
                line,
                col
            )

        return self.values[name]

    # Update an existing variable
    def assign(self, name, value, line, col):

        # Check whether variable exists
        if name not in self.values:
            raise LujinError(
                f"Undefined variable '{name}'",
                line,
                col
            )

        # Prevent constant reassignment
        if name in self.constants:
            raise LujinError(
                f"Cannot change constant '{name}'",
                line,
                col
            )

        # Update variable value
        self.values[name] = value