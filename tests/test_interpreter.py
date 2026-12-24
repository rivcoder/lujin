from lujin.interpreter import Interpreter
from lujin.parser import parse

from lujin.ast_nodes import (
    Literal,
    Variable,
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