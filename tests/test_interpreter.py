from lujin.interpreter import Interpreter
from lujin.parser import parse

from lujin.ast_nodes import (
    Literal,
    Variable,
    LetStmt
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




def run_and_capture(source, capsys):
    Interpreter().run(parse(source))
    return capsys.readouterr().out


def test_addition(capsys):
    assert run_and_capture("print 2 + 3", capsys) == "5\n"


def test_math_order(capsys):
    assert run_and_capture("print 2 + 3 * 4", capsys) == "14\n"


def test_parentheses(capsys):
    assert run_and_capture("print (2 + 3) * 4", capsys) == "20\n"


def test_division_whole_and_decimal(capsys):
    assert run_and_capture("print 6 / 3\nprint 7 / 2", capsys) == "2\n3.5\n"


def test_join_strings(capsys):
    assert run_and_capture('print "Hello, " + "Lujin"', capsys) == "Hello, Lujin\n"


def test_math_with_variable(capsys):
    assert run_and_capture("let year = 2026\nprint year + 1", capsys) == "2027\n"


def test_divide_by_zero():
    with pytest.raises(LujinError, match="divide by zero"):
        Interpreter().run(parse("print 1 / 0"))


def test_mixed_types():
    with pytest.raises(LujinError, match="string and number"):
        Interpreter().run(parse('print "a" + 1'))


def test_bool_is_not_a_number():
    with pytest.raises(LujinError, match="bool and number"):
        Interpreter().run(parse("print true + 1"))




def test_const_can_be_read(capsys):
    assert run_and_capture("const PI = 3\nprint PI", capsys) == "3\n"


def test_const_cannot_be_redeclared_with_let():
    with pytest.raises(LujinError, match="Cannot change constant 'PI'"):
        Interpreter().run(parse("const PI = 3\nlet PI = 4"))


def test_const_cannot_be_declared_twice():
    with pytest.raises(LujinError, match="Cannot change constant"):
        Interpreter().run(parse("const a = 1\nconst a = 2"))


def test_const_error_position():
    with pytest.raises(LujinError) as info:
        Interpreter().run(parse("const a = 1\nlet a = 2"))
    assert (info.value.line, info.value.col) == (2, 1)


def test_let_can_be_changed(capsys):
    assert run_and_capture("let x = 1\nlet x = 2\nprint x", capsys) == "2\n"


# TEST: Variable assignment updates existing value

def test_assignment_updates_existing_variable(capsys):
    assert run_and_capture(
        "let x = 10\nx = 5\nprint x",
        capsys
    ) == "5\n"


# TEST: Assignment to undefined variable

def test_assignment_to_undefined_variable():
    with pytest.raises(
        LujinError,
        match="Undefined variable 'x'"
    ) as error:
        Interpreter().run(parse("x = 5"))

    assert (error.value.line, error.value.col) == (1, 1)


# TEST: Constant cannot be reassigned

def test_assignment_cannot_change_constant():
    with pytest.raises(
        LujinError,
        match="Cannot change constant 'x'"
    ) as error:
        Interpreter().run(
            parse("const x = 10\nx = 20")
        )

    assert (error.value.line, error.value.col) == (2, 1)


# TEST: Simple negative number

def test_unary_negative_number(capsys):
    assert run_and_capture(
        "print -5",
        capsys
    ) == "-5\n"


# TEST: Negative expression with parentheses

def test_unary_negative_parentheses(capsys):
    assert run_and_capture(
        "print -(2 + 3)",
        capsys
    ) == "-5\n"


# TEST: Negative number inside expression

def test_unary_negative_in_expression(capsys):
    assert run_and_capture(
        "print 10 + -2",
        capsys
    ) == "8\n"


# TEST: Unary minus rejects strings

def test_unary_negative_rejects_string():
    with pytest.raises(
        LujinError,
        match="Cannot use unary '-' with string"
    ) as error:
        Interpreter().run(parse('print -"hello"'))

    assert (error.value.line, error.value.col) == (1, 7)


@pytest.mark.parametrize(
    ("source", "expected"),
    [
        ("0", True),
        ('""', True),
        ("none", False),
        ("false", False),
        ("42", True),
    ],
)
def test_lujin_truthiness(source, expected):
    interpreter = Interpreter()
    expression = parse(f"print {source}").statements[0].expression
    assert interpreter.is_truthy(interpreter.evaluate(expression)) is expected


def test_not_returns_boolean(capsys):
    assert run_and_capture(
        "print not false\nprint not 0\nprint not none",
        capsys,
    ) == "True\nFalse\nTrue\n"


@pytest.mark.parametrize(
    ("source", "expected"),
    [
        ("0 and true", True),
        ('"" and true', True),
        ("none and true", False),
        ("false and true", False),
        ("42 and true", True),
        ("none or true", True),
        ("false or false", False),
        ("0 or false", True),
    ],
)
def test_and_or_return_boolean_values(source, expected, capsys):
    assert run_and_capture(f"print {source}", capsys) == f"{expected}\n"


def test_and_or_short_circuit(capsys):
    assert run_and_capture(
        "print false and missing\nprint true or missing",
        capsys,
    ) == "False\nTrue\n"


def test_and_or_evaluate_right_when_needed():
    with pytest.raises(LujinError, match="Undefined variable 'missing'"):
        Interpreter().run(parse("print true and missing"))

    with pytest.raises(LujinError, match="Undefined variable 'missing'"):
        Interpreter().run(parse("print false or missing"))


# IF / ELSE EXECUTION TESTS

def test_if_true_branch(capsys):
    assert run_and_capture(
        'if true {\n    print "YES"\n}',
        capsys
    ) == "YES\n"


def test_if_false_without_else(capsys):
    assert run_and_capture(
        'if false {\n    print "YES"\n}',
        capsys
    ) == ""


def test_else_branch(capsys):
    assert run_and_capture(
        'if false {\n    print "YES"\n} else {\n    print "NO"\n}',
        capsys
    ) == "NO\n"


def test_else_if_branch(capsys):
    assert run_and_capture(
        'if false {\n    print "ONE"\n} else if true {\n    print "TWO"\n} else {\n    print "THREE"\n}',
        capsys
    ) == "TWO\n"


def test_nested_if(capsys):
    assert run_and_capture(
        'if true {\n    if true {\n        print "NESTED"\n    }\n}',
        capsys
    ) == "NESTED\n"


def test_if_uses_lujin_truthiness(capsys):
    assert run_and_capture(
        'if 0 {\n    print "ZERO"\n}\nif none {\n    print "NONE"\n}',
        capsys
    ) == "ZERO\n"




def test_comparison_operators_in_if(capsys):
    source = (
        'if 1 < 2 { print "lt" }\n'
        'if 2 > 1 { print "gt" }\n'
        'if 3 <= 3 { print "le" }\n'
        'if 3 >= 4 { print "no" } else { print "ge is false" }\n'
        'if 5 == 5 { print "eq" }\n'
        'if 5 != 6 { print "ne" }\n'
    )
    assert run_and_capture(source, capsys) == "lt\ngt\nle\nge is false\neq\nne\n"


def test_compare_strings(capsys):
    source = (
        'if "a" < "b" { print "alphabetical" }\n'
        'if "x" == "x" { print "same text" }\n'
    )
    assert run_and_capture(source, capsys) == "alphabetical\nsame text\n"


def test_equality_checks_the_type(capsys):
    source = (
        'if true == 1 { print "bad" } else { print "true is not 1" }\n'
        'if "1" == 1 { print "bad" } else { print "text is not a number" }\n'
        'if none == none { print "none equals none" }\n'
        'if 1 == 1.0 { print "1 equals 1.0" }\n'
    )
    assert run_and_capture(source, capsys) == (
        "true is not 1\ntext is not a number\nnone equals none\n1 equals 1.0\n"
    )


def test_compare_after_math(capsys):
    source = 'if 1 + 2 == 3 and 5 > 4 { print "math first" }\n'
    assert run_and_capture(source, capsys) == "math first\n"


def test_comparison_in_a_variable(capsys):
    source = 'let adult = 20 >= 18\nif adult { print "adult" }\n'
    assert run_and_capture(source, capsys) == "adult\n"


def test_ordering_needs_matching_types():
    with pytest.raises(LujinError, match="Cannot compare string and number"):
        Interpreter().run(parse('if "a" < 1 { }'))


def test_ordering_none_is_an_error():
    with pytest.raises(LujinError, match="Cannot compare none and number"):
        Interpreter().run(parse("if none < 1 { }"))


def test_compare_error_points_at_the_operator():
    with pytest.raises(LujinError) as info:
        Interpreter().run(parse('if "a" < 1 { }'))
    assert (info.value.line, info.value.col) == (1, 8)
