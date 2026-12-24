
from .errors import LujinRuntimeError


class Environment:

    def __init__(self):
        self.values = {}
        self.constants = set()

    # Store a variable
    def define(self, name, value):
        self.values[name] = value

    # Store a constant
    def define_constant(self, name, value):
        self.values[name] = value
        self.constants.add(name)

    # Retrieve a variable or constant
    def get(self, name, line, col):

        if name not in self.values:
            raise LujinRuntimeError(
                f"Undefined variable '{name}'",
                line,
                col
            )

        return self.values[name]

    # Update an existing variable
    def assign(self, name, value, line, col):

        # Check whether variable exists
        if name not in self.values:
            raise LujinRuntimeError(
                f"Undefined variable '{name}'",
                line,
                col
            )

        # Prevent constant reassignment
        if name in self.constants:
            raise LujinRuntimeError(
                f"Cannot reassign constant '{name}'",
                line,
                col
            )

        # Update variable value
        self.values[name] = value
