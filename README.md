# Lujin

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

## A taste

```
let name = "Riv"
let year = 2026
print "Hello, " + name
print year + 1
```

## What works today

| Feature | Status |
| --- | --- |
| `print`, `let` | Works |
| Numbers, strings, `+ - * /`, parentheses | Works |
| `//` comments, errors with line and column | Works |
| `const` | Read by the parser, not run yet |
| Changing a variable (`x = 2`) | Not yet |
| `if`, `loop`, `fn` | Planned |
| Frontend, backend and data features | Long-term goal |

To learn the language, read [the learning guide](docs/learn.md). The exact rules are in [the grammar](docs/grammar.md), which also lists assignment before it is built.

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
| `lujin/cli.py` | Runs a `.lujin` file |

## Running the tests

```
pip install pytest
python -m pytest
```

## Team

- **Anshul Lilhare**, Founder: interpreter and runtime
- **Rashika Kaushal Jain (Riv)**, Co-Founder: syntax, grammar, lexer and parser


Contact: yqtronteam@gmail.com