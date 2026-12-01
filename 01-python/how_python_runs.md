# How Python Runs Your Code
Processors only understand machine instructions. Python gets from your text to those instructions in a different way than C++.

## C++: compile ahead of time
```
source.cpp --compiler--> machine code (executable) --CPU runs it directly--> result
```
- Compilation happens once, before you run.
- The executable is specific to a CPU type and operating system.
- Types are known at compile time, so the compiler can optimise heavily.

## Python: compile to bytecode, then interpret
```
source.py --compile--> bytecode --Python virtual machine runs it--> result
                                  (a program written in C that reads
                                   bytecode one instruction at a time)
```
1. **Compile**: Python translates your source into **bytecode**, a compact list of simple instructions for a virtual machine. This happens automatically every time you run a file.
2. **Cache**: for imported modules the bytecode is saved in `__pycache__/*.pyc`, so the next import skips compiling. This is why you see that folder (and why `.gitignore` excludes it).
3. **Interpret**: the **Python virtual machine** (PVM) loops over the bytecode instructions and executes each one.

The standard implementation, **CPython**, is itself a C program. Other implementations exist (PyPy has a just-in-time compiler that is often much faster).

## Why Python is slower than C++
- Every `a + b` must first check the types of `a` and `b` at run time, then look up how to add them. C++ decided that when compiling.
- Every value is a full object on the heap (see `memory.md`).
- Each bytecode instruction is run by a loop in C rather than directly by the CPU.

## Why that is also a strength
- No compile step: edit and run, or try things at the `>>>` prompt.
- Dynamic typing: the same function works for ints, floats and anything else that supports `+`.
- The slow parts are replaceable. NumPy, pandas and many libraries run their inner loops in compiled C.

## Seeing bytecode
The `dis` module shows the instructions. Run `python bytecode_demo.py`.
```py
import dis
def add(a, b):
    return a + b
dis.dis(add)
```
Typical output (names vary between Python versions):
```
LOAD_FAST   a
LOAD_FAST   b
BINARY_OP   +         (BINARY_ADD in Python 3.10 and older)
RETURN_VALUE
```
Read it like assembly: push `a`, push `b`, add the top two, return the result. A **stack machine** does the work.

## Key takeaways
1. Python compiles to bytecode and then interprets it. C++ compiles to machine code.
2. `.pyc` files in `__pycache__` are cached bytecode.
3. Run-time type checks and object overhead are the main costs.
4. For speed, move heavy loops into libraries written in C (NumPy), use processes (section 16), or use a faster implementation.

## Exercises
1. Run `bytecode_demo.py`. Find the instruction that does the addition.
2. Disassemble a function with a `for` loop and find the jump instruction that goes back to the top.
3. Time `sum(range(1_000_000))` against a `for` loop that adds the numbers. Why is the first faster?
