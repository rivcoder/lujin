from lujin.interpreter import Interpreter
from lujin.parser import parse

from lujin.ast_nodes import (
    Literal,
    Variable,
    BinaryOp,
    LetStmt,
    ConstStmt,
    AssignStmt
)

from lujin.errors import LujinError

import pytest


def test_evaluate_literals():

    interpreter = Interpreter()

    values = [
        10,
        25.5,
        "Hello LUJIN",
        True,
        False,
        None
    ]

    for value in values:
        node = Literal(value, 1, 1)
        assert interpreter.evaluate(node) == value


def test_print_number(capsys):

    interpreter = Interpreter()
    program = parse("print 10")

    interpreter.run(program)

    captured = capsys.readouterr()
    assert captured.out == "10\n"


def test_print_string(capsys):

    interpreter = Interpreter()
    program = parse('print "Hello LUJIN"')

    interpreter.run(program)

    captured = capsys.readouterr()
    assert captured.out == "Hello LUJIN\n"


def test_multiple_prints(capsys):

    interpreter = Interpreter()

    program = parse("""
print 10
print "Hello"
print true
print false
print none
""")

    interpreter.run(program)

    captured = capsys.readouterr()

    assert captured.out == (
        "10\nHello\nTrue\nFalse\nNone\n"
    )
def test_variable_storage_and_retrieval():

    interpreter = Interpreter()

    declaration = LetStmt(
        "age",
        Literal(18, 1, 11),
        1,
        1
    )

    interpreter.execute(declaration)

    variable = Variable("age", 2, 7)

    assert interpreter.evaluate(variable) == 18


def test_undefined_variable():

    interpreter = Interpreter()

    variable = Variable("unknown", 1, 1)

    with pytest.raises(LujinError):
        interpreter.evaluate(variable)
def test_constant_storage_and_retrieval():

    interpreter = Interpreter()

    declaration = ConstStmt(
        "age",
        Literal(18, 1, 13),
        1,
        1
    )

    interpreter.execute(declaration)

    variable = Variable("age", 2, 7)

    assert interpreter.evaluate(variable) == 18

    assert "age" in interpreter.environment.constants


    # TEST 8: Variable Assignment

def test_variable_assignment():

    interpreter = Interpreter()

    declaration = LetStmt(
        "age",
        Literal(18, 1, 11),
        1,
        1
    )

    interpreter.execute(declaration)

    assignment = AssignStmt(
        "age",
        Literal(20, 2, 1),
        2,
        1
    )

    interpreter.execute(assignment)

    assert interpreter.evaluate(
        Variable("age", 3, 7)
    ) == 20


# TEST 9: Constant Reassignment

def test_constant_reassignment():

    interpreter = Interpreter()

    declaration = ConstStmt(
        "age",
        Literal(18, 1, 13),
        1,
        1
    )

    interpreter.execute(declaration)

    assignment = AssignStmt(
        "age",
        Literal(20, 2, 1),
        2,
        1
    )

    with pytest.raises(
        LujinError,
        match="Cannot reassign constant"
    ):
        interpreter.execute(assignment)


# TEST 10: Undefined Variable Assignment

def test_assignment_to_undefined_variable():

    interpreter = Interpreter()

    assignment = AssignStmt(
        "score",
        Literal(95, 1, 1),
        1,
        1
    )

    with pytest.raises(
        LujinError,
        match="Undefined variable"
    ):
        interpreter.execute(assignment)
# TEST 11: Addition

def test_addition():

    interpreter = Interpreter()

    expression = BinaryOp(
        "+",
        Literal(10, 1, 1),
        Literal(20, 1, 6),
        1,
        4
    )

    result = interpreter.evaluate(expression)

    assert result == 30

# TEST 12: Subtraction

def test_subtraction():

    interpreter = Interpreter()

    expression = BinaryOp(
        "-",
        Literal(30, 1, 1),
        Literal(10, 1, 6),
        1,
        4
    )

    result = interpreter.evaluate(expression)

    assert result == 20

# TEST 13: Multiplication

def test_multiplication():

    interpreter = Interpreter()

    expression = BinaryOp(
        "*",
        Literal(10, 1, 1),
        Literal(20, 1, 6),
        1,
        4
    )

    result = interpreter.evaluate(expression)

    assert result == 200

# TEST 14: Division

def test_division():

    interpreter = Interpreter()

    expression = BinaryOp(
        "/",
        Literal(20, 1, 1),
        Literal(4, 1, 6),
        1,
        4
    )

    result = interpreter.evaluate(expression)

    assert result == 5.0

# TEST 15: Division by Zero

def test_division_by_zero():

    interpreter = Interpreter()

    expression = BinaryOp(
        "/",
        Literal(20, 1, 1),
        Literal(0, 1, 6),
        1,
        4
    )

    with pytest.raises(LujinError, match="Division by zero"):
        interpreter.evaluate(expression)

def test_invalid_operand_types():

    interpreter = Interpreter()

    expression = BinaryOp(
        "-",
        Literal("Hello", 1, 1),
        Literal(10, 1, 11),
        1,
        9
    )

    with pytest.raises(LujinError, match="requires numbers"):
        interpreter.evaluate(expression)

# TEST 17: Nested Arithmetic Expression

def test_nested_arithmetic_expression():

    interpreter = Interpreter()

    inner_expression = BinaryOp(
        "+",
        Literal(10, 1, 2),
        Literal(20, 1, 7),
        1,
        5
    )

    expression = BinaryOp(
        "*",
        inner_expression,
        Literal(2, 1, 13),
        1,
        1
    )

    result = interpreter.evaluate(expression)

    assert result == 60

# TEST 16: Invalid Operand Types

def test_invalid_operand_types():

    interpreter = Interpreter()

    expression = BinaryOp(
        "-",
        Literal("Hello", 1, 1),
        Literal(10, 1, 11),
        1,
        9
    )

    with pytest.raises(LujinError, match="requires numbers"):
        interpreter.evaluate(expression)

# TEST 18: Decimal Addition

def test_decimal_addition():

    interpreter = Interpreter()

    expression = BinaryOp(
        "+",
        Literal(5.5, 1, 1),
        Literal(2.25, 1, 7),
        1,
        5
    )

    result = interpreter.evaluate(expression)

    assert result == 7.75

# TEST 19: Decimal Multiplication

# TEST 20: Decimal Division

def test_decimal_division():

    interpreter = Interpreter()

    expression = BinaryOp(
        "/",
        Literal(7.5, 1, 1),
        Literal(2.5, 1, 6),
        1,
        5
    )

    result = interpreter.evaluate(expression)

    assert result == 3.0

# TEST 21: Decimal Subtraction

def test_decimal_subtraction():

    interpreter = Interpreter()

    expression = BinaryOp(
        "-",
        Literal(9.75, 1, 1),
        Literal(2.5, 1, 7),
        1,
        5
    )

    result = interpreter.evaluate(expression)

    assert result == 7.25

# TEST 22: Negative Numbers

def test_negative_numbers():

    interpreter = Interpreter()

    expression = BinaryOp(
        "+",
        Literal(-10, 1, 1),
        Literal(3, 1, 7),
        1,
        5
    )

    result = interpreter.evaluate(expression)

    assert result == -7

# TEST 23: Mixed Integer and Decimal

def test_mixed_numeric_arithmetic():

    interpreter = Interpreter()

    expression = BinaryOp(
        "+",
        Literal(10, 1, 1),
        Literal(2.5, 1, 6),
        1,
        4
    )

    result = interpreter.evaluate(expression)

    assert result == 12.5

# TEST 24: String Concatenation

def test_string_concatenation():

    interpreter = Interpreter()

    expression = BinaryOp(
        "+",
        Literal("Hello ", 1, 1),
        Literal("LUJIN", 1, 8),
        1,
        7
    )

    result = interpreter.evaluate(expression)

    assert result == "Hello LUJIN"

def test_decimal_multiplication():

    interpreter = Interpreter()

    expression = BinaryOp(
        "*",
        Literal(2.5, 1, 1),
        Literal(4.0, 1, 6),
        1,
        5
    )

    result = interpreter.evaluate(expression)

    assert result == 10.0

# TEST 25: Invalid String and Number Addition

def test_invalid_string_number_addition():

    interpreter = Interpreter()

    expression = BinaryOp(
        "+",
        Literal("Hello", 1, 1),
        Literal(10, 1, 11),
        1,
        9
    )

    with pytest.raises(
        LujinError,
        match="requires two numbers or two strings"
    ):
        interpreter.evaluate(expression)

# TEST 26: Division Error Location

def test_division_error_location():

    interpreter = Interpreter()

    expression = BinaryOp(
        "/",
        Literal(20, 1, 1),
        Literal(0, 1, 6),
        7,
        12
    )

    with pytest.raises(LujinError) as error:
        interpreter.evaluate(expression)

    assert error.value.line == 7
    assert error.value.col == 12

    assert str(error.value) == (
        "line 7, col 12: Division by zero"
    )