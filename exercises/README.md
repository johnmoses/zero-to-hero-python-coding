# Exercises
Practice problems for sections 1-10, with automatic checking. Reading code teaches you to recognise it. Writing it teaches you to produce it.

## How it works
Each section has a folder (for example `05-lists/`) containing:
| File | Purpose |
|---|---|
| `exercises.md` | The problems, with examples |
| `exNN_name.py` | **Your file.** Each function is empty. Fill it in |
| `test_exNN_name.py` | Checks your answers. Do not edit |
| `solutions/` | Reference answers. Look only after you have tried |

## Quick primer on functions
These exercises are written as functions, which are covered fully in section 11. For now you only need this:
```py
def add(a, b):        # name and inputs
    return a + b      # the answer you hand back
```
Replace the line `raise NotImplementedError` with your own lines, ending with a `return`.

## Workflow
1. Finish the matching lesson (for example section 5, Lists).
2. Open `exercises/05-lists/exercises.md` and `ex05_lists.py`.
3. Solve one function.
4. Run the tests from the repo root (with your virtual environment active, see `01-python/environment.md`):
   ```sh
   python -m pytest exercises/05-lists -v
   ```
5. Red means a case failed. Read the message, fix one thing, run again. Green means done.
6. To run a single function: `python -m pytest exercises/05-lists -k rotate`

Running `pytest` with no folder from the repo root also collects these exercises, and they fail until you solve them. Always name the folder.

## Reading a failure
```
assert rotate([1, 2, 3], 4) == [3, 1, 2]
E  assert [1, 2, 3] == [3, 1, 2]
```
The left side is what your function returned. The right side is what the test expected.

## For maintainers
Solutions and tests are the source of truth. `build_stubs.py` regenerates the starter files and `exercises.md` from the solutions' docstrings. It overwrites starter files, so run it only on a clean checkout. To check the tests themselves, copy a solution over its starter file in a scratch folder and run pytest there. All tests must pass.
