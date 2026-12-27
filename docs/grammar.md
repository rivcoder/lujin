# Lujin Grammar (v0.1)

## Rules we decided
- No semicolons: a new line ends a statement.
- Strings use double quotes. Single quotes inside a string are normal text.
- Comments start with `//` and run to the end of the line.
- Variables are created with `let`, and constants with `const`.
- No type annotations in v0.1.
- Blocks use braces `{ }`. The opening `{` stays on the same line as `if` / `else` / `loop`.
- `else` goes on the same line as the closing `}` of the `if` block.
- Comparisons do not chain: `a < b < c` is not allowed.
- Words are used for logic: `and`, `or`, `not`.
- One loop keyword, `loop`, with three shapes (see below).
- Ranges like `1..5` are end-exclusive: they include 1 and stop before 5. In v0.1 they can only be used in a `loop` header.
- `break` ends the current loop. `continue` skips to the next round. Both are only allowed inside a loop.
- `stop` ends the whole program and is allowed anywhere.

## Grammar (EBNF)

```
program      = { NEWLINE | statement } EOF
statement    = printStmt | letStmt | constStmt | assignStmt
             | ifStmt | loopStmt | breakStmt | continueStmt | stopStmt
printStmt    = "print" expression
letStmt      = "let" IDENT "=" expression
constStmt    = "const" IDENT "=" expression
assignStmt   = IDENT "=" expression
ifStmt       = "if" expression block [ "else" ( ifStmt | block ) ]
loopStmt     = "loop" [ forHeader | expression ] block
forHeader    = IDENT "in" arith ".." arith
breakStmt    = "break"
continueStmt = "continue"
stopStmt     = "stop"
block        = "{" { NEWLINE | statement } "}"

expression   = orExpr
orExpr       = andExpr { "or" andExpr }
andExpr      = notExpr { "and" notExpr }
notExpr      = "not" notExpr | comparison
comparison   = arith [ ( "==" | "!=" | "<" | ">" | "<=" | ">=" ) arith ]
arith        = term { ("+" | "-") term }
term         = unary { ("*" | "/") unary }
unary        = "-" unary | factor
factor       = NUMBER | STRING | "true" | "false" | "none" | IDENT | "(" expression ")"
```

## The three loop shapes
| Shape | Meaning |
|---|---|
| `loop { ... }` | repeat forever (leave with `break` or `stop`) |
| `loop condition { ... }` | repeat while the condition is true |
| `loop i in 1..5 { ... }` | count: `i` is 1, 2, 3, 4 |

The parser decides which shape it is by looking right after `loop`:
- `{` means forever
- a name followed by `in` means counting
- anything else is a condition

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
| Rule | Parser |
|---|---|
| print, let, const, assignment | done |
| math, parentheses, variables | done |
| negative numbers | done |
| comparisons | done |
| `and`, `or`, `not` | done |
| `if` / `else` and blocks | done |
| `loop` (three shapes) | planned |
| `break`, `continue`, `stop` | planned |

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
loop i in 1..4 {
  print i
}
```

```
let n = 3
loop n > 0 {
  print n
  n = n - 1
}
```

```
let tries = 0
loop {
  tries = tries + 1
  if tries == 3 {
    break
  }
}
print "stopped after 3"
```