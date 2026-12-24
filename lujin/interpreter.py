
from .ast_nodes import (
    Literal,
    Variable,
    BinaryOp,
    PrintStmt,
    LetStmt,
    ConstStmt,
    AssignStmt,
    Program
)

from .errors import LujinRuntimeError
from .environment import Environment


class Interpreter:

    def __init__(self):
        # Create variable and constant storage
        self.environment = Environment()

    # --------------------------------
    # EXPRESSION EVALUATION
    # --------------------------------

    def evaluate(self, expression):

        # Handle literal values
        if isinstance(expression, Literal):
            return expression.value

        # Handle variables
        if isinstance(expression, Variable):
            return self.environment.get(
                expression.name,
                expression.line,
                expression.col
            )

        # Handle mathematical expressions
        if isinstance(expression, BinaryOp):
            left = self.evaluate(expression.left)
            right = self.evaluate(expression.right)

            op = expression.op

            if op == "+":
                if type(left) is str and type(right) is str:
                    return left + right

                if self._is_number(left) and self._is_number(right):
                    return left + right

                raise LujinRuntimeError(
                    "Operator '+' requires two numbers or two strings",
                    expression.line,
                    expression.col
                )

            if op == "-":
                self._check_numbers(left, right, expression)
                return left - right

            if op == "*":
                self._check_numbers(left, right, expression)
                return left * right

            if op == "/":
                self._check_numbers(left, right, expression)

                if right == 0:
                    raise LujinRuntimeError(
                        "Division by zero",
                        expression.line,
                        expression.col
                    )

                return left / right

            raise LujinRuntimeError(
                f"Unknown operator '{op}'",
                expression.line,
                expression.col
            )

        raise LujinRuntimeError(
            f"Unsupported expression: {type(expression).__name__}",
            expression.line,
            expression.col
        )

    # --------------------------------
    # HELPER FUNCTIONS
    # --------------------------------

    def _is_number(self, value):
        return type(value) in (int, float)

    def _check_numbers(self, left, right, expression):

        if not self._is_number(left) or not self._is_number(right):
            raise LujinRuntimeError(
                f"Operator '{expression.op}' requires numbers",
                expression.line,
                expression.col
            )

    # --------------------------------
    # STATEMENT EXECUTION
    # --------------------------------

    def execute(self, statement):

        # Print statement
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

        # Constant declaration
        if isinstance(statement, ConstStmt):

            value = self.evaluate(statement.value)

            self.environment.define_constant(
                statement.name,
                value
            )

            return

        # Variable assignment
        if isinstance(statement, AssignStmt):

            value = self.evaluate(statement.value)

            self.environment.assign(
                statement.name,
                value,
                statement.line,
                statement.col
            )

            return

        raise LujinRuntimeError(
            f"Unsupported statement: {type(statement).__name__}",
            statement.line,
            statement.col
        )

    # --------------------------------
    # COMPLETE PROGRAM EXECUTION
    # --------------------------------

    def run(self, program):

        if not isinstance(program, Program):
            raise TypeError("Expected a Lujin Program")

        for statement in program.statements:
            self.execute(statement)
