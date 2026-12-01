# Introduction

This section centers on how to get started with python programming language

Software is a set of instructions for the computer to perform a task. Here is a binary program below

10001011011000010001000001001110

## Python interactive shell

We can also enter code and run them in python shell without creating any files.

```py
>>> print("Hello!")
# Hello!
```

```py
print("    *    ")
print("   ***   ")
print("  *****  ")
print("    *    ")
print("    *    ")
print("    *    ")
```

Running a simple Program

```py
print('Hello World!')
```

## What is python
Python is a general-purpose programming language created by Guido van Rossum and first released in 1991. It is known for readable code that looks close to plain English. Python is **interpreted** (see [how_python_runs.md](./how_python_runs.md)), **dynamically typed** (a name can refer to any kind of value, see [memory.md](./memory.md)) and comes with a large standard library.

## Where do we need python in computing
- Web back ends and APIs (sections 25-28)
- Data analysis and visualisation (NumPy, pandas)
- Machine learning and AI
- Automation and scripting: renaming files, processing reports, testing
- Scientific computing and teaching
Python is usually not the first choice for operating systems, device drivers or high-performance games. That is where C and C++ are used, and why this course compares the two.

## Who is using python
Companies such as Google, Netflix, Instagram and Dropbox use it in production, as do research labs, banks and universities. Many of the tools you will meet in this course (Django, Flask, FastAPI, pandas) are Python projects used by thousands of teams.

## Python keywords

False               class               from                or
None                continue            global              pass
True                def                 if                  raise
and                 del                 import              return
as                  elif                in                  try
assert              else                is                  while
async               except              lambda              with
await               finally             nonlocal            yield
break               for                 not  

How do you get this from the command line?

```py
>>> import keyword
>>> keyword.kwlist
['False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await', 'break', 'class', 'continue', 'def', 'del', 'elif', 'else', 'except', 'finally', 'for', 'from', 'global', 'if', 'import', 'in', 'is', 'lambda', 'nonlocal', 'not', 'or', 'pass', 'raise', 'return', 'try', 'while', 'with', 'yield']
>>> len(keyword.kwlist)
35
```

## Comments
Comments are notes for humans. Python ignores them. See `comments.py`.
```py
# A single-line comment
x = 5  # a comment after code
```
Explain *why* the code does something, not *what* it does when that is obvious.

## Capturing user input
`input()` shows a prompt, waits for the user to press Enter, and returns what was typed **as a string**.
```py
name = input('Your name: ')
age = int(input('Your age: '))    # convert text to a number
print(f'{name} will be {age + 1} next year')
```
If the user types text that is not a number, `int()` raises `ValueError` (see [12-exceptions](../12-exceptions/)).

## Conceptual Hierarchy

1. Programs are composed of modules.
2. Modules contain statements.
3. Statements contain expressions.
4. Expressions create and process objects.

## Virtual environment
A virtual environment is an isolated folder with its own Python and packages, so projects do not conflict. It is built into Python:
```sh
python3 -m venv .venv
source .venv/bin/activate    # Windows: .venv\Scripts\activate
```
Full setup guide: [environment.md](./environment.md). Check yours with `python env_info.py`.
## Environment management

Manage dependencies using `pip` and lock them for reproducibility:

```sh
pip install requests
pip freeze > requirements.txt
pip install -r requirements.txt
```

Use `pyenv` to manage multiple Python versions on the same machine.

When something breaks, see [debugging.md](./debugging.md).

How your code runs: [how_python_runs.md](./how_python_runs.md) (bytecode, `bytecode_demo.py`). How data is stored: [memory.md](./memory.md).

## Problem solving with code

Coding means writing instructions that a computer can understand and execute for outputs. A good problem-solving approach:

1. Understand the problem
2. Break it into smaller steps
3. Write code for each step
4. Test and refine

```py
# Example: sum of a list
numbers = [1, 2, 3, 4, 5]
total = sum(numbers)
print(total)  # 15
```
