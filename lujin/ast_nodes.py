"""AST node types for Lujin. The parser builds these; the interpreter runs them."""

from dataclasses import dataclass


# ---------- Expressions (things that produce a value) ----------

@dataclass
class Literal:
    value: object      # a number, string, True, False, or None
    line: int
    col: int


@dataclass
class Variable:
    name: str
    line: int
    col: int


@dataclass
class BinaryOp:
    op: str            # "+", "-", "*", "/", comparisons, "and", "or"
    left: object
    right: object
    line: int
    col: int


@dataclass
class UnaryOp:
    op: str            # "-" (negative sign) or "not"
    operand: object
    line: int
    col: int


# ---------- Statements (things that do something) ----------

@dataclass
class PrintStmt:
    expression: object
    line: int
    col: int


@dataclass
class LetStmt:
    name: str
    value: object
    line: int
    col: int


@dataclass
class ConstStmt:
    name: str
    value: object
    line: int
    col: int


@dataclass
class AssignStmt:
    name: str
    value: object
    line: int
    col: int


@dataclass
class Block:
    statements: list   # the statements between { and }
    line: int
    col: int


@dataclass
class IfStmt:
    condition: object
    then_block: object     # a Block
    else_branch: object    # a Block, another IfStmt (else if), or None
    line: int
    col: int


# ---------- The whole program ----------

@dataclass
class Program:
    statements: list