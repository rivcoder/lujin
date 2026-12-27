import pytest
from lujin.parser import parse
from lujin.ast_nodes import (
    AssignStmt, BinaryOp, Block, BreakStmt, ConstStmt, ContinueStmt, IfStmt,
    LetStmt, LoopStmt, PrintStmt, Literal, RangeLoopStmt, StopStmt, UnaryOp,
    Variable,
)
from lujin.errors import LujinError


def test_print_number():
    program = parse("print 5")
    stmt = program.statements[0]
    assert isinstance(stmt, PrintStmt)
    assert isinstance(stmt.expression, Literal)
    assert stmt.expression.value == 5


def test_print_string():
    stmt = parse('print "hi"').statements[0]
    assert stmt.expression.value == "hi"


def test_print_true_false_none():
    values = [parse(f"print {w}").statements[0].expression.value
              for w in ("true", "false", "none")]
    assert values == [True, False, None]


def test_two_statements_and_blank_lines():
    program = parse('print 1\n\nprint 2\n')
    assert len(program.statements) == 2


def test_position_is_kept():
    stmt = parse("\nprint 7").statements[0]
    assert (stmt.line, stmt.col) == (2, 1)


def test_missing_value():
    with pytest.raises(LujinError, match="expected a value"):
        parse("print")


def test_extra_token_on_line():
    with pytest.raises(LujinError, match="expected end of line"):
        parse("print 1 2")


def test_unknown_statement():
    with pytest.raises(LujinError, match="unexpected"):
        parse("in")


def test_let_number():
    stmt = parse("let age = 20").statements[0]
    assert isinstance(stmt, LetStmt)
    assert stmt.name == "age"
    assert stmt.value.value == 20


def test_let_string():
    stmt = parse('let name = "Riv"').statements[0]
    assert stmt.name == "name"
    assert stmt.value.value == "Riv"


def test_let_position():
    stmt = parse("\nlet x = 1").statements[0]
    assert (stmt.line, stmt.col) == (2, 1)


def test_let_missing_name():
    with pytest.raises(LujinError, match="expected a name"):
        parse("let = 5")


def test_let_missing_equals():
    with pytest.raises(LujinError, match="expected '='"):
        parse("let x 5")


def test_let_missing_value():
    with pytest.raises(LujinError, match="expected a value"):
        parse("let x =")


def test_print_variable():
    stmt = parse("print age").statements[0]
    assert isinstance(stmt.expression, Variable)
    assert stmt.expression.name == "age"


def test_let_from_variable():
    stmt = parse("let b = a").statements[0]
    assert isinstance(stmt.value, Variable)
    assert stmt.value.name == "a"


def test_addition():
    expr = parse("print 1 + 2").statements[0].expression
    assert isinstance(expr, BinaryOp)
    assert expr.op == "+"
    assert expr.left.value == 1
    assert expr.right.value == 2


def test_multiplication_binds_tighter():
    expr = parse("print 2 + 3 * 4").statements[0].expression
    assert expr.op == "+"
    assert expr.right.op == "*"


def test_parentheses_change_order():
    expr = parse("print (2 + 3) * 4").statements[0].expression
    assert expr.op == "*"
    assert expr.left.op == "+"


def test_subtraction_is_left_to_right():
    expr = parse("print 10 - 4 - 3").statements[0].expression
    assert expr.op == "-"
    assert expr.left.op == "-"
    assert expr.right.value == 3


def test_missing_closing_paren():
    with pytest.raises(LujinError, match="expected '\\)'"):
        parse("print (2 + 3")


def test_missing_right_side():
    with pytest.raises(LujinError, match="expected a value"):
        parse("print 2 +")


def test_const_number():
    stmt = parse("const PI = 3").statements[0]
    assert isinstance(stmt, ConstStmt)
    assert stmt.name == "PI"
    assert stmt.value.value == 3


def test_const_with_math():
    stmt = parse("const total = 2 + 3").statements[0]
    assert stmt.value.op == "+"


def test_const_missing_name():
    with pytest.raises(LujinError, match="expected a name after 'const'"):
        parse("const = 5")


def test_const_missing_equals():
    with pytest.raises(LujinError, match="expected '='"):
        parse("const x 5")


def test_assignment():
    stmt = parse("age = 21").statements[0]
    assert isinstance(stmt, AssignStmt)
    assert stmt.name == "age"
    assert stmt.value.value == 21


def test_assignment_with_math():
    stmt = parse("x = y + 1").statements[0]
    assert stmt.value.op == "+"


def test_assignment_missing_equals():
    with pytest.raises(LujinError, match="expected '=' after 'age'"):
        parse("age 5")


def test_assignment_missing_value():
    with pytest.raises(LujinError, match="expected a value"):
        parse("age =")


def test_bare_name_is_an_error():
    with pytest.raises(LujinError, match="expected '='"):
        parse("age")


def test_negative_number():
    expr = parse("print -5").statements[0].expression
    assert isinstance(expr, UnaryOp)
    assert expr.op == "-"
    assert expr.operand.value == 5


def test_minus_after_operator():
    expr = parse("print 5 - -3").statements[0].expression
    assert expr.op == "-"
    assert isinstance(expr.right, UnaryOp)


def test_negative_binds_tighter_than_multiply():
    expr = parse("print 2 * -3").statements[0].expression
    assert expr.op == "*"
    assert isinstance(expr.right, UnaryOp)


def test_negative_of_parentheses():
    expr = parse("print -(2 + 3)").statements[0].expression
    assert isinstance(expr, UnaryOp)
    assert expr.operand.op == "+"


def test_double_negative():
    expr = parse("print --4").statements[0].expression
    assert isinstance(expr.operand, UnaryOp)


def test_minus_without_value():
    with pytest.raises(LujinError, match="expected a value"):
        parse("print -")


def test_less_than():
    expr = parse("print 1 < 2").statements[0].expression
    assert isinstance(expr, BinaryOp)
    assert expr.op == "<"
    assert expr.left.value == 1
    assert expr.right.value == 2


def test_all_comparison_operators():
    for op in ("==", "!=", "<", ">", "<=", ">="):
        expr = parse(f"print 1 {op} 2").statements[0].expression
        assert expr.op == op


def test_math_binds_tighter_than_comparison():
    expr = parse("print 1 + 2 == 3").statements[0].expression
    assert expr.op == "=="
    assert expr.left.op == "+"


def test_comparison_in_let():
    stmt = parse("let ok = 5 != 4").statements[0]
    assert stmt.value.op == "!="


def test_comparisons_cannot_be_chained():
    with pytest.raises(LujinError, match="cannot be chained"):
        parse("print 1 < 2 < 3")


def test_comparison_missing_right_side():
    with pytest.raises(LujinError, match="expected a value"):
        parse("print 1 <")


def test_and():
    expr = parse("print a and b").statements[0].expression
    assert isinstance(expr, BinaryOp)
    assert expr.op == "and"


def test_or():
    expr = parse("print a or b").statements[0].expression
    assert expr.op == "or"


def test_not():
    expr = parse("print not a").statements[0].expression
    assert isinstance(expr, UnaryOp)
    assert expr.op == "not"
    assert expr.operand.name == "a"


def test_and_binds_tighter_than_or():
    expr = parse("print a or b and c").statements[0].expression
    assert expr.op == "or"
    assert expr.right.op == "and"


def test_not_binds_tighter_than_and():
    expr = parse("print not a and b").statements[0].expression
    assert expr.op == "and"
    assert isinstance(expr.left, UnaryOp)


def test_comparison_binds_tighter_than_not():
    expr = parse("print not a == b").statements[0].expression
    assert expr.op == "not"
    assert expr.operand.op == "=="


def test_logic_with_comparisons():
    expr = parse("print x > 1 and y < 2").statements[0].expression
    assert expr.op == "and"
    assert expr.left.op == ">"
    assert expr.right.op == "<"


def test_parentheses_change_logic_order():
    expr = parse("print (a or b) and c").statements[0].expression
    assert expr.op == "and"
    assert expr.left.op == "or"


def test_and_missing_right_side():
    with pytest.raises(LujinError, match="expected a value"):
        parse("print a and")


def test_not_missing_value():
    with pytest.raises(LujinError, match="expected a value"):
        parse("print not")


def test_if_one_line():
    stmt = parse("if x { print 1 }").statements[0]
    assert isinstance(stmt, IfStmt)
    assert stmt.condition.name == "x"
    assert len(stmt.then_block.statements) == 1
    assert stmt.else_branch is None


def test_if_multiline_block():
    stmt = parse("if x {\n  print 1\n  print 2\n}").statements[0]
    assert len(stmt.then_block.statements) == 2


def test_if_else():
    stmt = parse("if x {\n  print 1\n} else {\n  print 2\n}").statements[0]
    assert isinstance(stmt.else_branch, Block)
    assert len(stmt.else_branch.statements) == 1


def test_else_if_chain():
    stmt = parse("if a {\n} else if b {\n} else {\n}").statements[0]
    assert isinstance(stmt.else_branch, IfStmt)
    assert isinstance(stmt.else_branch.else_branch, Block)


def test_if_condition_with_logic():
    stmt = parse("if a > 1 and b < 2 {\n}").statements[0]
    assert stmt.condition.op == "and"


def test_nested_if():
    stmt = parse("if a {\n  if b {\n    print 1\n  }\n}").statements[0]
    assert isinstance(stmt.then_block.statements[0], IfStmt)


def test_statement_after_if():
    program = parse("if x {\n}\nprint 1")
    assert len(program.statements) == 2


def test_if_missing_brace():
    with pytest.raises(LujinError, match="to start the block"):
        parse("if x print 1")


def test_if_missing_close_brace():
    with pytest.raises(LujinError, match="to close the block"):
        parse("if x {\n  print 1\n")


def test_if_missing_condition():
    with pytest.raises(LujinError, match="expected a value"):
        parse("if {\n}")


def test_else_on_its_own_line():
    with pytest.raises(LujinError, match="unexpected 'else'"):
        parse("if x {\n}\nelse {\n}")


def test_stray_close_brace():
    with pytest.raises(LujinError, match="unexpected"):
        parse("print 1 }")


def test_loop_forever():
    stmt = parse("loop {\n  break\n}").statements[0]
    assert isinstance(stmt, LoopStmt)
    assert stmt.condition is None
    assert isinstance(stmt.body.statements[0], BreakStmt)


def test_loop_while_condition():
    stmt = parse("loop n > 0 {\n  n = n - 1\n}").statements[0]
    assert isinstance(stmt, LoopStmt)
    assert stmt.condition.op == ">"


def test_loop_variable_condition():
    stmt = parse("loop x { print x }").statements[0]
    assert isinstance(stmt, LoopStmt)
    assert stmt.condition.name == "x"


def test_loop_range():
    stmt = parse("loop i in 1..5 {\n  print i\n}").statements[0]
    assert isinstance(stmt, RangeLoopStmt)
    assert stmt.name == "i"
    assert stmt.start.value == 1
    assert stmt.end.value == 5


def test_loop_range_with_math():
    stmt = parse("loop i in a + 1..b * 2 {\n}").statements[0]
    assert stmt.start.op == "+"
    assert stmt.end.op == "*"


def test_break_and_continue_inside_loop():
    stmt = parse("loop {\n  continue\n  break\n}").statements[0]
    kinds = [type(s) for s in stmt.body.statements]
    assert kinds == [ContinueStmt, BreakStmt]


def test_break_inside_if_inside_loop():
    stmt = parse("loop {\n  if x {\n    break\n  }\n}").statements[0]
    inner_if = stmt.body.statements[0]
    assert isinstance(inner_if.then_block.statements[0], BreakStmt)


def test_stop_anywhere():
    assert isinstance(parse("stop").statements[0], StopStmt)
    inner = parse("if x { stop }").statements[0].then_block.statements[0]
    assert isinstance(inner, StopStmt)


def test_break_outside_loop():
    with pytest.raises(LujinError, match="can only be used inside a loop"):
        parse("break")


def test_continue_outside_loop():
    with pytest.raises(LujinError, match="can only be used inside a loop"):
        parse("continue")


def test_break_in_if_outside_loop():
    with pytest.raises(LujinError, match="inside a loop"):
        parse("if x {\n  break\n}")


def test_break_after_loop_ends():
    with pytest.raises(LujinError, match="inside a loop"):
        parse("loop {\n}\nbreak")


def test_range_missing_dots():
    with pytest.raises(LujinError, match="in the range"):
        parse("loop i in 1 5 {\n}")


def test_loop_missing_close_brace():
    with pytest.raises(LujinError, match="to close the block"):
        parse("loop {\n  print 1\n")


def test_stop_with_extra_token():
    with pytest.raises(LujinError, match="expected end of line"):
        parse("stop 5")