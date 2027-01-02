# Lujin

![Tests](https://github.com/rivcoder/lujin/actions/workflows/tests.yml/badge.svg)

A programming language built from scratch by the **YQTRON** team. The goal is one readable language for frontend, backend and data.

> **Status: very early (v0.1 in progress).** Lujin can run small programs. It is not ready for real projects.

## Quick start

You need Python 3 and Git. There is nothing else to install to run Lujin.

```
git clone https://github.com/rivcoder/lujin.git
cd lujin
python -m lujin.cli examples/hello.lujin
```

Output:

```
Hello, Lujin!
```

To try the language line by line, start the REPL (type `exit` to leave):

```
python -m lujin.cli
```

## A taste

```
let name = "Riv"
let year = 2026
print "Hello, " + name
print year + 1

let raining = false
if raining {
  print "take an umbrella"
} else {
  print "enjoy the sun"
}
```

## What works today

| Feature | Status |
| --- | --- |
| `print`, `let`, `const`, changing a variable (`x = 2`) | Works |
| Numbers, strings, `+ - * /`, negative numbers, parentheses | Works |
| `and`, `or`, `not` | Works |
| `if` / `else if` / `else` | Works |
| REPL (`python -m lujin.cli`) | Works |
| `//` comments, errors with line and column | Works |
| Comparisons (`== != < > <= >=`) | Parsed, not run yet |
| `loop`, `break`, `continue`, `stop` | Parsed, not run yet |
| `fn` (functions) | Designed, not built yet |
| Frontend, backend and data features | Long-term goal |

To learn the language, read [the learning guide](docs/learn.md). The exact rules are in [the grammar](docs/grammar.md), and the choices behind them are in [the design decisions](docs/decisions.md).

## How it works

```
source code -> lexer -> tokens -> parser -> tree -> interpreter -> output
```

| File | Job |
| --- | --- |
| `lujin/lexer.py` | Splits text into tokens |
| `lujin/parser.py` | Turns tokens into a tree |
| `lujin/ast_nodes.py` | Defines the tree's parts |
| `lujin/interpreter.py` | Runs the tree |
| `lujin/environment.py` | Stores variables |
| `lujin/errors.py` | The shared error type |
| `lujin/cli.py` | Runs a `.lujin` file, or starts the REPL |

## Examples

The `examples` folder has small Lujin programs. Each one has a matching `.out` file with the output it must print, and the tests run every pair automatically.

## Running the tests

```
pip install pytest
python -m pytest
```

## Team

- **Anshul Lilhare**, Founder: interpreter and runtime
- **Rashika Kaushal Jain (Riv)**, Co-Founder: syntax, grammar, lexer and parser


Contact: yqtronteam@gmail.com