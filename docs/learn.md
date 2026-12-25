# Learn Lujin (v0.1)

Every example here runs today. Save it in a file ending in `.lujin`, then run it from the project folder:

```
python -m lujin.cli myfile.lujin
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

## 4. Maths

```
print 2 + 3 * 4
print (2 + 3) * 4
print 7 / 2
```

Output: `14`, `20`, `3.5`. `*` and `/` happen before `+` and `-`.

## 5. Joining text

```
let name = "Riv"
print "Hello, " + name
```

You can't add text to a number. `"age " + 20` is an error.

## 6. Reading errors

```
print x
```

```
Error: line 1, col 7: Undefined variable 'x'
```

Go to that line and column, then fix what the message names.

## Not supported yet

- `const` and changing a variable
- Negative numbers such as `-5` (write `0 - 5`)
- Comparisons, `if`, `loop` and functions

## Practice

1. Print your name.
2. Store two numbers and print their total.
3. Make an error on purpose and read the message.