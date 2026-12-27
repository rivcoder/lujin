"""Lujin parser: turns a list of tokens into an AST (see docs/grammar.md)."""

from .ast_nodes import (
    AssignStmt, BinaryOp, Block, BreakStmt, ConstStmt, ContinueStmt, IfStmt,
    LetStmt, Literal, LoopStmt, PrintStmt, Program, RangeLoopStmt, StopStmt,
    UnaryOp, Variable,
)
from .errors import LujinError
from .lexer import tokenize

COMPARISON_OPS = ("==", "!=", "<", ">", "<=", ">=")


class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
        self.loop_depth = 0  # how many loops we are inside right now

    # ---------- helpers ----------

    def peek(self):
        return self.tokens[self.pos]

    def advance(self):
        tok = self.tokens[self.pos]
        if tok.type != "EOF":
            self.pos += 1
        return tok

    def is_keyword(self, word):
        tok = self.peek()
        return tok.type == "KEYWORD" and tok.value == word

    def describe(self, tok):
        if tok.type == "EOF":
            return "end of file"
        if tok.type == "NEWLINE":
            return "end of line"
        return repr(tok.value)

    def error(self, message, tok=None):
        tok = tok or self.peek()
        raise LujinError(message, tok.line, tok.col)

    # ---------- program and statements ----------

    def parse_program(self):
        statements = []
        while self.peek().type != "EOF":
            if self.peek().type == "NEWLINE":
                self.advance()
                continue
            statements.append(self.parse_statement())
        return Program(statements)

    def parse_statement(self):
        if self.is_keyword("print"):
            return self.parse_print()
        if self.is_keyword("let"):
            return self.parse_declaration(LetStmt)
        if self.is_keyword("const"):
            return self.parse_declaration(ConstStmt)
        if self.is_keyword("if"):
            stmt = self.parse_if()
            self.end_of_statement()
            return stmt
        if self.is_keyword("loop"):
            stmt = self.parse_loop()
            self.end_of_statement()
            return stmt
        if self.is_keyword("break") or self.is_keyword("continue"):
            return self.parse_jump()
        if self.is_keyword("stop"):
            return self.parse_stop()
        if self.is_keyword("else"):
            self.error("unexpected 'else' (it must be on the same line as the closing '}' of an if)")
        if self.peek().type == "IDENT":
            return self.parse_assignment()
        self.error(f"unexpected {self.describe(self.peek())}")

    def parse_print(self):
        tok = self.advance()  # the 'print' keyword
        value = self.parse_expression()
        self.end_of_statement()
        return PrintStmt(value, tok.line, tok.col)

    def parse_declaration(self, node_class):
        tok = self.advance()  # the 'let' or 'const' keyword
        word = tok.value
        name_tok = self.peek()
        if name_tok.type != "IDENT":
            self.error(f"expected a name after '{word}', found {self.describe(name_tok)}")
        self.advance()
        eq = self.peek()
        if eq.type != "OP" or eq.value != "=":
            self.error(f"expected '=' after the name, found {self.describe(eq)}")
        self.advance()
        value = self.parse_expression()
        self.end_of_statement()
        return node_class(name_tok.value, value, tok.line, tok.col)

    def parse_assignment(self):
        name_tok = self.advance()  # the variable name
        eq = self.peek()
        if eq.type != "OP" or eq.value != "=":
            self.error(f"expected '=' after '{name_tok.value}', found {self.describe(eq)}")
        self.advance()
        value = self.parse_expression()
        self.end_of_statement()
        return AssignStmt(name_tok.value, value, name_tok.line, name_tok.col)

    def parse_if(self):
        tok = self.advance()  # the 'if' keyword
        condition = self.parse_expression()
        then_block = self.parse_block()
        else_branch = None
        if self.is_keyword("else"):
            self.advance()
            if self.is_keyword("if"):
                else_branch = self.parse_if()
            else:
                else_branch = self.parse_block()
        return IfStmt(condition, then_block, else_branch, tok.line, tok.col)

    def parse_loop(self):
        tok = self.advance()  # the 'loop' keyword
        nxt = self.peek()
        after = self.tokens[self.pos + 1] if self.pos + 1 < len(self.tokens) else nxt
        if nxt.type == "OP" and nxt.value == "{":
            body = self.parse_loop_body()
            return LoopStmt(None, body, tok.line, tok.col)
        if nxt.type == "IDENT" and after.type == "KEYWORD" and after.value == "in":
            return self.parse_range_loop(tok)
        condition = self.parse_expression()
        body = self.parse_loop_body()
        return LoopStmt(condition, body, tok.line, tok.col)

    def parse_range_loop(self, tok):
        name_tok = self.advance()  # the counter name
        self.advance()  # the 'in' keyword
        start = self.parse_arith()
        dots = self.peek()
        if dots.type != "OP" or dots.value != "..":
            self.error(f"expected '..' in the range, found {self.describe(dots)}")
        self.advance()
        end = self.parse_arith()
        body = self.parse_loop_body()
        return RangeLoopStmt(name_tok.value, start, end, body, tok.line, tok.col)

    def parse_loop_body(self):
        self.loop_depth += 1
        body = self.parse_block()
        self.loop_depth -= 1
        return body

    def parse_jump(self):
        tok = self.advance()  # 'break' or 'continue'
        if self.loop_depth == 0:
            self.error(f"'{tok.value}' can only be used inside a loop", tok)
        self.end_of_statement()
        node = BreakStmt if tok.value == "break" else ContinueStmt
        return node(tok.line, tok.col)

    def parse_stop(self):
        tok = self.advance()  # the 'stop' keyword
        self.end_of_statement()
        return StopStmt(tok.line, tok.col)

    def parse_block(self):
        open_tok = self.peek()
        if open_tok.type != "OP" or open_tok.value != "{":
            self.error(f"expected '{{' to start the block, found {self.describe(open_tok)}")
        self.advance()
        statements = []
        while True:
            tok = self.peek()
            if tok.type == "NEWLINE":
                self.advance()
                continue
            if tok.type == "OP" and tok.value == "}":
                self.advance()
                break
            if tok.type == "EOF":
                self.error("expected '}' to close the block, found end of file", open_tok)
            statements.append(self.parse_statement())
        return Block(statements, open_tok.line, open_tok.col)

    def end_of_statement(self):
        tok = self.peek()
        if tok.type == "NEWLINE":
            self.advance()
        elif tok.type == "OP" and tok.value == "}":
            pass  # a block can end on the same line as its last statement
        elif tok.type != "EOF":
            self.error(f"expected end of line, found {self.describe(tok)}")

    # ---------- expressions ----------

    def parse_expression(self):
        return self.parse_or()

    def parse_or(self):
        left = self.parse_and()
        while self.is_keyword("or"):
            op = self.advance()
            right = self.parse_and()
            left = BinaryOp("or", left, right, op.line, op.col)
        return left

    def parse_and(self):
        left = self.parse_not()
        while self.is_keyword("and"):
            op = self.advance()
            right = self.parse_not()
            left = BinaryOp("and", left, right, op.line, op.col)
        return left

    def parse_not(self):
        if self.is_keyword("not"):
            tok = self.advance()
            operand = self.parse_not()
            return UnaryOp("not", operand, tok.line, tok.col)
        return self.parse_comparison()

    def parse_comparison(self):
        left = self.parse_arith()
        tok = self.peek()
        if tok.type == "OP" and tok.value in COMPARISON_OPS:
            op = self.advance()
            right = self.parse_arith()
            after = self.peek()
            if after.type == "OP" and after.value in COMPARISON_OPS:
                self.error("comparisons cannot be chained", after)
            return BinaryOp(op.value, left, right, op.line, op.col)
        return left

    def parse_arith(self):
        left = self.parse_term()
        while self.peek().type == "OP" and self.peek().value in ("+", "-"):
            op = self.advance()
            right = self.parse_term()
            left = BinaryOp(op.value, left, right, op.line, op.col)
        return left

    def parse_term(self):
        left = self.parse_unary()
        while self.peek().type == "OP" and self.peek().value in ("*", "/"):
            op = self.advance()
            right = self.parse_unary()
            left = BinaryOp(op.value, left, right, op.line, op.col)
        return left

    def parse_unary(self):
        tok = self.peek()
        if tok.type == "OP" and tok.value == "-":
            self.advance()
            operand = self.parse_unary()
            return UnaryOp("-", operand, tok.line, tok.col)
        return self.parse_factor()

    def parse_factor(self):
        tok = self.peek()
        if tok.type in ("NUMBER", "STRING"):
            self.advance()
            return Literal(tok.value, tok.line, tok.col)
        if tok.type == "KEYWORD" and tok.value in ("true", "false", "none"):
            self.advance()
            values = {"true": True, "false": False, "none": None}
            return Literal(values[tok.value], tok.line, tok.col)
        if tok.type == "IDENT":
            self.advance()
            return Variable(tok.value, tok.line, tok.col)
        if tok.type == "OP" and tok.value == "(":
            self.advance()
            inner = self.parse_expression()
            close = self.peek()
            if close.type != "OP" or close.value != ")":
                self.error(f"expected ')', found {self.describe(close)}")
            self.advance()
            return inner
        self.error(f"expected a value, found {self.describe(tok)}")


def parse(source):
    return Parser(tokenize(source)).parse_program()