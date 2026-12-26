# Lujin Grammar (v0.1)

## Rules we decided
- No semicolons: a new line ends a statement.
- Strings use double quotes. Single quotes inside a string are normal text.
- Comments start with `//` and run to the end of the line.
- Variables are created with `let`, and constants with `const`.
- No type annotations in v0.1.
- Blocks use braces `{ }`. The opening `{` stays on the same line as `if` / `else`.
- `else` goes on the same line as the closing `}` of the `if` block.
- Comparisons do not chain: `a < b < c` is not allowed.
- Words are used for logic: `and`, `or`, `not`.

## Grammar (EBNF)

```
program     = { NEWLINE | statement } EOF
statement   = printStmt | letStmt | constStmt | assignStmt | ifStmt
printStmt   = "print" expression
letStmt     = "let" IDENT "=" expression
constStmt   = "const" IDENT "=" expression
assignStmt  = IDENT "=" expression
ifStmt      = "if" expression block [ "else" ( ifStmt | block ) ]
block       = "{" { NEWLINE | statement } "}"

expression  = orExpr
orExpr      = andExpr { "or" andExpr }
andExpr     = notExpr { "and" notExpr }
notExpr     = "not" notExpr | comparison
comparison  = arith [ ( "==" | "!=" | "<" | ">" | "<=" | ">=" ) arith ]
arith       = term { ("+" | "-") term }
term        = unary { ("*" | "/") unary }
unary       = "-" unary | factor
factor      = NUMBER | STRING | "true" | "false" | "none" | IDENT | "(" expression ")"
```

## Order of operations (strongest first)
1. Parentheses `( )`
2. Negative sign `-5`
3. `*` and `/`
4. `+` and `-`
5. Comparisons: `==  !=  <  >  <=  >=`
6. `not`
7. `and`
8. `or`

## Status
| Rule | State |
|---|---|
| print, let, const, assignment | implemented |
| math: `+ - * /`, parentheses, variables | implemented |
| negative numbers (`unary`) | planned |
| comparisons | planned |
| `and`, `or`, `not` | planned |
| `if` / `else` and blocks | planned |

## Examples

```
let name = "Riv"
print "Hello, " + name
```

```
let age = 20
if age >= 18 {
  print "Welcome!"
} else {
  print "Too young"
}
```

```
let score = 75
if score > 90 {
  print "A"
} else if score > 60 and score <= 90 {
  print "B"
} else {
  print "Try again"
}
```