# Learn Lujin (v0.1)

Every example here runs today. Save it in a file ending in `.lujin`, then run it from the project folder:

```
python -m lujin.cli myfile.lujin
```

To try a short line without making a file, start the REPL with no file name, and type `exit` to leave:

```
python -m lujin.cli
```

## 1. Print something

```
print "Hello, Lujin!"
```

Strings use double quotes. Single quotes inside are normal text: `"hi, 'Riv'"`.

## 2. Comments

```
// Lujin ignores this line
print 1  // and this part
```

## 3. Variables

```
let name = "Riv"
let age = 20
print name
print age
```

A name starts with a letter or `_`, and can't be a keyword. There are no semicolons: one statement per line.

## 4. Changing a variable

```
let score = 10
score = score + 5
print score
```

`let` creates a variable. After that, write `score = ...` without `let` to change it.

## 5. Constants

```
const PI = 3
print PI
```

A `const` can never change. `PI = 4` gives `Cannot change constant 'PI'`.

## 6. Maths

```
print 2 + 3 * 4
print (2 + 3) * 4
print 7 / 2
print -5 + 2
```

Output: `14`, `20`, `3.5`, `-3`. `*` and `/` happen before `+` and `-`.

## 7. Joining text

```
let name = "Riv"
print "Hello, " + name
```

You can't add text to a number. `"age " + 20` is an error.

## 8. Making decisions

```
let raining = false
if raining {
  print "take an umbrella"
} else {
  print "enjoy the sun"
}
```

Use `else if` for more choices. The first one that is true runs, and the rest are skipped:

```
let sunny = true
if not sunny {
  print "cloudy"
} else if sunny {
  print "bright"
} else {
  print "who knows"
}
```

Write `else` on the same line as the closing `}`.

## 9. What counts as true?

Only `false` and `none` count as false. Everything else is true, including `0` and empty text.

```
if 0 {
  print "0 counts as true"
}
if none {
  print "this never prints"
} else {
  print "none counts as false"
}
```

## 10. and, or, not

```
let sunny = true
let warm = false
if sunny and not warm {
  print "sunny but cool"
}
if warm or sunny {
  print "at least one is true"
}
```

## 11. Reading errors

```
print x
```

```
Error: line 1, col 7: Undefined variable 'x'
```

Go to that line and column, then fix what the message names.

## Not supported yet

- Comparisons such as `==`, `<` and `>=` (they parse but don't run yet)
- `loop`, `break`, `continue` and `stop`
- Functions (`fn`)

## Practice

1. Print your name.
2. Store two numbers and print their total.
3. Make a variable, change it, and print it.
4. Use `if` and `else` with a variable set to `true` or `false`.
5. Make an error on purpose and read the message.