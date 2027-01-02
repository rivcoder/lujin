# Lujin Design Decisions (v0.1)

## Philosophy (from the roadmap)
- One language for frontend and backend, and later data.
- Easy to learn, hard to outgrow.
- Readable error messages, with the exact line and column.
- Original syntax and a growing set of built-in tools.

## Decisions

| Topic | Choice | Status |
|---|---|---|
| Output | `print` | decided |
| Variables | `let` for variables, `const` for constants | decided |
| Type annotations | none in v0.1: `let name = "Riv"` | decided |
| End of statement | a new line (no semicolons) | decided |
| Strings | double quotes; single quotes inside are normal text | decided |
| Comments | `//` to the end of the line | decided |
| Logic | the words `and`, `or`, `not` | decided |
| Loops | one keyword, `loop`, with three shapes | decided |
| `stop` | ends the whole program, not just a loop | decided |
| Blocks | braces `{ }`; `else` on the same line as `}` | accepted in the grammar |
| Ranges | `1..5` stops before 5 | accepted in the grammar |
| Numbers | one number type; `6 / 3` prints `2` | proposed |
| Truthiness | only `false` and `none` are false; everything else is true, including `0` and `""` | decided |
| `and` / `or` | always return `true` or `false`, and short-circuit | proposed |
| Typing | dynamic in v0.1; a type checker is planned for v0.2 | proposed |
| Memory model | managed by Python in v0.1; own VM and garbage collector planned for v0.3 | proposed |
| Error handling | an error stops the program and shows line and column; `try` / `catch` is reserved for v0.2 | proposed |
| Concurrency | not in v0.1; `async` / `await` are reserved | proposed |

## Functions and scope (decided, implementation paused until v0.1 is finished)

| Topic | Choice | Status |
|---|---|---|
| Declaration | `fn add(a, b) { ... }`, called as `add(1, 2)` | decided |
| Return | `return expression`, or a bare `return` (gives `none`); only allowed inside a function | decided |
| Block scope | every `{ }` block has its own scope; a `let` inside a block is not visible after the `}` | decided |
| Function order | no hoisting: a function must be defined before the call runs (top to bottom, like Python) | decided |
| Reading outer variables | a function may read outer variables and constants | decided |
| Changing outer variables | only with `global x` at the top of the function; otherwise an error with a hint | decided |
| Closures | none in v0.1; functions can only be declared at the top level | proposed |
| Recursion | supported, with a call-depth limit | proposed |
| Arguments | the count must match exactly; no defaults or varargs | proposed |
| Nested functions, overloading | not in v0.1 | proposed |

## Error categories (added by Anshul)
- Lexical error: the text cannot be split into tokens, like an unterminated string.
- Syntax error: the tokens do not follow the grammar.
- Runtime error: something goes wrong while the program runs, like dividing by zero.

## Reserved for later versions
`struct enum match import export module try catch fail finally async await screen component route model server`

`global` will become a keyword when functions are implemented.