from .ast_nodes import (
    Literal,
    Variable,
    PrintStmt,
    LetStmt,
    Program
)

from .errors import LujinError
from .environment import Environment


class Interpreter:

    def __init__(self):
        self.environment = Environment()

    # Evaluate expressions
    def evaluate(self, expression):

        # Literal values
        if isinstance(expression, Literal):
            return expression.value

        # Variables
        if isinstance(expression, Variable):
            return self.environment.get(
                expression.name,
                expression.line,
                expression.col
            )

        raise LujinError(
            f"Unsupported expression: {type(expression).__name__}",
            expression.line,
            expression.col
        )

    # Execute statements
    def execute(self, statement):

        # Print
        if isinstance(statement, PrintStmt):
            value = self.evaluate(statement.expression)
            print(value)
            return

        # Variable declaration
        if isinstance(statement, LetStmt):
            value = self.evaluate(statement.value)

            self.environment.define(
                statement.name,
                value
            )
            return

        raise LujinError(
            f"Unsupported statement: {type(statement).__name__}",
            statement.line,
            statement.col
        )

    # Run complete program
    def run(self, program):

        if not isinstance(program, Program):
            raise TypeError("Expected a Lujin Program")

        for statement in program.statements:
            self.execute(statement)