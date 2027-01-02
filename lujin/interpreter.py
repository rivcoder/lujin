from .ast_nodes import (
    AssignStmt,
    BinaryOp,
    IfStmt,
    ConstStmt,
    Literal,
    UnaryOp,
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

    def is_truthy(self, value):
        # LUJIN v0.1: only false and none are falsey; every other value is truthy.
        return value is not False and value is not None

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

        # Unary operations
        if isinstance(expression, UnaryOp):

            operand = self.evaluate(expression.operand)

            if expression.op == "not":
                return not self.is_truthy(operand)

            if expression.op == "-":

                if not self.is_number(operand):
                    raise LujinError(
                        f"Cannot use unary '-' with {self.type_name(operand)}",
                        expression.line,
                        expression.col
                    )

                return -operand

            raise LujinError(
                f"Unknown unary operator '{expression.op}'",
                expression.line,
                expression.col
            )

        # Math: + - * /
        if isinstance(expression, BinaryOp):
            left = self.evaluate(expression.left)

            if expression.op == "and":
                if not self.is_truthy(left):
                    return False
                return self.is_truthy(self.evaluate(expression.right))

            if expression.op == "or":
                if self.is_truthy(left):
                    return True
                return self.is_truthy(self.evaluate(expression.right))

            right = self.evaluate(expression.right)
            return self.calculate(expression, left, right)

        raise LujinError(
            f"Unsupported expression: {type(expression).__name__}",
            expression.line,
            expression.col
        )

    # Calculate one math operation
    def calculate(self, node, left, right):
        op = node.op

        # Comparisons: == != < > <= >=
        if op in ("==", "!=", "<", ">", "<=", ">="):
            return self.compare(node, left, right)

        # "+" also joins two strings
        if op == "+" and isinstance(left, str) and isinstance(right, str):
            return left + right

        if not self.is_number(left) or not self.is_number(right):
            raise LujinError(
                f"Cannot use '{op}' with {self.type_name(left)} "
                f"and {self.type_name(right)}",
                node.line,
                node.col
            )

        if op == "+":
            return left + right
        if op == "-":
            return left - right
        if op == "*":
            return left * right
        if op == "/":
            if right == 0:
                raise LujinError(
                    "Cannot divide by zero",
                    node.line,
                    node.col
                )
            result = left / right
            # 6 / 3 gives 2, not 2.0
            return int(result) if result == int(result) else result

        raise LujinError(
            f"Unknown operator '{op}'",
            node.line,
            node.col
        )

    # Compare two values
    def compare(self, node, left, right):
        op = node.op

        # == and != work on any two values. Different types are never equal,
        # so true == 1 is false.
        if op in ("==", "!="):
            same = self.type_name(left) == self.type_name(right) and left == right
            return same if op == "==" else not same

        # < > <= >= need two numbers or two strings
        both_numbers = self.is_number(left) and self.is_number(right)
        both_strings = isinstance(left, str) and isinstance(right, str)
        if not (both_numbers or both_strings):
            raise LujinError(
                f"Cannot compare {self.type_name(left)} "
                f"and {self.type_name(right)}",
                node.line,
                node.col
            )

        if op == "<":
            return left < right
        if op == ">":
            return left > right
        if op == "<=":
            return left <= right
        return left >= right

    def is_number(self, value):
        # True and False are not numbers in Lujin
        return isinstance(value, (int, float)) and not isinstance(value, bool)

    def type_name(self, value):
        if isinstance(value, bool):
            return "bool"
        if value is None:
            return "none"
        if isinstance(value, str):
            return "string"
        return "number"

    # Execute statements
    def execute(self, statement):

        # Conditional execution
        if isinstance(statement, IfStmt):
            if self.is_truthy(self.evaluate(statement.condition)):
                for child in statement.then_block.statements:
                    self.execute(child)
            elif statement.else_branch is not None:
                if isinstance(statement.else_branch, IfStmt):
                    self.execute(statement.else_branch)
                else:
                    for child in statement.else_branch.statements:
                        self.execute(child)
            return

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
                value,
                statement.line,
                statement.col
            )
            return

        # Constant declaration
        if isinstance(statement, ConstStmt):
            value = self.evaluate(statement.value)

            self.environment.define_constant(
                statement.name,
                value,
                statement.line,
                statement.col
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