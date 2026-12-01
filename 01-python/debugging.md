# Debugging
Every program has bugs. Debugging is a skill with a method, not guesswork.

## 1. Read the traceback
Python prints the chain of calls that led to the error. **Read it bottom to top.**
```
Traceback (most recent call last):
  File "debug_traceback.py", line 12, in <module>
    average([])
  File "debug_traceback.py", line 8, in average
    return total / len(numbers)
ZeroDivisionError: division by zero
```
- The **last line** is the error type and message.
- The line above it is where it happened.
- Lines further up show who called that code.

Common errors:
| Error | Usual cause |
|---|---|
| `SyntaxError` | Typo: missing colon, bracket or quote |
| `IndentationError` | Inconsistent spaces in a block |
| `NameError` | Using a name that was never defined, or misspelled |
| `TypeError` | Wrong type for an operation, e.g. `'a' + 1` |
| `ValueError` | Right type, bad value, e.g. `int('abc')` |
| `IndexError` / `KeyError` | Position or key that does not exist |
| `AttributeError` | Object has no such attribute or method (often `None`) |
| `ModuleNotFoundError` | Not installed, or the venv is not active |

See `debug_traceback.py`.

## 2. A method that works
1. **Reproduce** it. Find the smallest input that fails.
2. **Read** the error. What does it literally say?
3. **Guess** one cause (a hypothesis).
4. **Check** it with a print, an assertion or the debugger.
5. **Fix** one thing, then re-run. Repeat.

Change one thing at a time. If you change five, you will not know which one mattered.

## 3. Print debugging
Quick and often enough.
```py
print('total =', total)
print(f'{total=}')            # prints: total=15
print(repr(value), type(value))  # repr shows hidden whitespace and quotes
```
Remove prints when done. For anything lasting, use `logging` (see section 12).

## 4. Assertions
State what must be true. The program stops at the first place it is not.
```py
assert len(items) > 0, 'items must not be empty'
```
See `debug_buggy.py`.

## 5. The debugger (pdb)
A debugger pauses your program so you can look inside it.
```py
breakpoint()      # execution pauses here (Python 3.7+)
```
Or run a whole script under it: `python -m pdb script.py`.

At the `(Pdb)` prompt:
| Command | Action |
|---|---|
| `l` | list source around the current line |
| `n` | run the next line (step over calls) |
| `s` | step into a function call |
| `c` | continue until the next breakpoint |
| `p expr` | print an expression, e.g. `p total` |
| `pp expr` | pretty-print |
| `w` | show the call stack |
| `u` / `d` | move up / down the stack |
| `b 25` | set a breakpoint at line 25 |
| `r` | run until the current function returns |
| `q` | quit |

Set `PYTHONBREAKPOINT=0` to disable every `breakpoint()` without editing code.
After a crash, `python -m pdb -c continue script.py` drops you into the debugger at the failing line.

See `debug_breakpoint.py`.

## 6. Editor debuggers
VS Code, PyCharm and Kiro let you click in the margin to set a breakpoint, run in debug mode, and see variables and the call stack in side panels. It is the same idea as pdb with a visual interface.

## 7. Logic bugs without an error
The program runs but gives the wrong answer. Technique:
- Work an example **by hand** and compare to each printed step.
- **Bisect**: print the state halfway through. Is it already wrong? Search the first half, otherwise the second.
- **Explain it aloud** line by line (rubber duck debugging). You often spot the bug mid-sentence.

## 8. Common beginner bugs to recognise
- Modifying a list while looping over it.
- `=` instead of `==`.
- Mutable default arguments and shared references (see `memory.md`).
- Off-by-one errors with `range()` and slices.
- Forgetting `return`, so the function gives `None`.
- Comparing `input()` text with numbers (`input` always returns `str`).

## Key takeaways
1. Read the traceback from the bottom.
2. Reproduce, hypothesise, check, fix, one change at a time.
3. Use `print`, `assert` and `breakpoint()` as tools of different strength.
4. When stuck, shrink the problem.

## Exercises
1. Run `debug_traceback.py` and name the error, the file line and the function that called it.
2. `debug_buggy.py` has three bugs. Find each using only `breakpoint()` or `print`, not by reading the answer comments.
3. Run `debug_breakpoint.py`, step through it with `n` and `s`, and print `total` at each step.
