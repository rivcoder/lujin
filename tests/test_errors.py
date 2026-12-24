from lujin.errors import (
    LujinError,
    LujinLexicalError,
    LujinSyntaxError,
    LujinRuntimeError
)

import pytest

from lujin.ast_nodes import BinaryOp, Literal
from lujin.interpreter import Interpreter
from lujin.environment import Environment
from lujin.lexer import tokenize
from lujin.parser import parse
# TEST 1: Base Error

def test_base_lujin_error():

    error = LujinError("Something went wrong", 1, 5)

    assert error.message == "Something went wrong"
    assert error.line == 1
    assert error.col == 5
    assert error.category == "Lujin Error"


# TEST 2: Lexical Error

def test_lexical_error():

    error = LujinLexicalError(
        "Unexpected character '@'",
        2,
        5
    )

    assert isinstance(error, LujinError)
    assert error.category == "Lexical Error"
    assert error.line == 2
    assert error.col == 5


# TEST 3: Syntax Error

def test_syntax_error():

    error = LujinSyntaxError(
        "Expected a value",
        3,
        8
    )

    assert isinstance(error, LujinError)
    assert error.category == "Syntax Error"
    assert error.line == 3
    assert error.col == 8


# TEST 4: Runtime Error

def test_runtime_error():

    error = LujinRuntimeError(
        "Division by zero",
        7,
        12
    )

    assert isinstance(error, LujinError)
    assert error.category == "Runtime Error"
    assert error.line == 7
    assert error.col == 12

    assert str(error) == "line 7, col 12: Division by zero"

# TEST 5: Actual Runtime Error Classification

def test_interpreter_runtime_error_category():

    interpreter = Interpreter()

    expression = BinaryOp(
        "/",
        Literal(20, 7, 1),
        Literal(0, 7, 6),
        7,
        12
    )

    with pytest.raises(LujinRuntimeError) as error:
        interpreter.evaluate(expression)

    assert error.value.category == "Runtime Error"
    assert error.value.line == 7
    assert error.value.col == 12

# TEST 6: Environment Undefined Variable Error

def test_environment_undefined_variable_category():

    environment = Environment()

    with pytest.raises(LujinRuntimeError) as error:
        environment.get("unknown", 4, 9)

    assert error.value.category == "Runtime Error"
    assert error.value.line == 4
    assert error.value.col == 9

# TEST 7: Environment Constant Reassignment Error

def test_environment_constant_reassignment_category():

    environment = Environment()

    environment.define_constant("age", 18)

    with pytest.raises(LujinRuntimeError) as error:
        environment.assign("age", 20, 5, 2)

    assert error.value.category == "Runtime Error"
    assert error.value.line == 5
    assert error.value.col == 2

# TEST 8: Actual Lexical Error Classification

def test_lexer_lexical_error_category():

    source = "print 1\n  @"

    with pytest.raises(LujinLexicalError) as error:
        tokenize(source)

    assert error.value.category == "Lexical Error"
    assert error.value.line == 2
    assert error.value.col == 3

# TEST 9: Actual Parser Syntax Error Classification

def test_parser_syntax_error_category():

    with pytest.raises(LujinSyntaxError) as error:
        parse("print")

    assert error.value.category == "Syntax Error"
    assert error.value.line == 1
    assert error.value.col == 6