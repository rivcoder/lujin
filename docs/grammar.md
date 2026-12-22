# Lujin Grammar (v0.1)

## Rules we decided
- No semicolons: a new line ends a statement.
- Strings use double quotes. Single quotes inside a string are normal text.
- Comments start with `//` and run to the end of the line.
- Variables are created with `let`, and constants with `const`.
- No type annotations in v0.1.

## Grammar (EBNF)

```
program     = { NEWLINE | statement } EOF
statement   = printStmt | letStmt | constStmt | assignStmt
printStmt   = "print" expression
letStmt     = "let" IDENT "=" expression
constStmt   = "const" IDENT "=" expression
assignStmt  = IDENT "=" expression
expression  = term { ("+" | "-") term }
term        = factor { ("*" | "/") factor }
factor      = NUMBER | STRING | "true" | "false" | "none" | IDENT | "(" expression ")"
```

## Example

```
let name = "Riv"
print "Hello, " + name
```