# Computer Memory and Python Variables
In C++ you manage memory yourself: you declare a type, the compiler reserves bytes, and you may allocate and free memory by hand. Python does this for you, but it still happens. Understanding it explains many "surprising" behaviours (copying lists, `is` vs `==`, mutable default arguments).

## 1. How a computer stores data
Memory (RAM) is a long row of numbered boxes. Each box holds one byte (8 bits) and has an **address**.
```
address:  1000  1001  1002  1003  ...
value:    00001010 00000000 00000000 00000000
```
- A bit is 0 or 1. A byte is 8 bits (0-255).
- Larger values use several bytes. The integer 10 in C++ (`int`) uses 4 bytes at a fixed address.
- Programs get two main areas of memory:
  - **Stack**: fast, automatic. Holds function calls and local names. Cleaned up when a function returns.
  - **Heap**: flexible, long-lived. Holds objects whose size or lifetime is not known in advance.

## 2. C++ vs Python
| | C++ | Python |
|---|---|---|
| Variable | A named memory location that holds the value | A **name** that points to an object |
| Type | Attached to the variable (`int x`) | Attached to the object (`type(x)`) |
| Size | Fixed by type (`sizeof(int)` = 4) | Objects carry extra info (type, reference count) |
| Allocation | Manual (`new` / `delete`) or stack | Automatic, always on the heap |
| Freeing | You (or RAII / smart pointers) | Garbage collector (reference counting + cycle collector) |
| Pointers | Explicit (`int* p = &x`) | Hidden: every variable is effectively a reference |

C++:
```cpp
int x = 10;     // x IS the memory holding 10
int y = x;      // copies the 10 into a new box
y = 20;         // x is still 10
```
Python:
```py
x = 10          # x is a label stuck onto an int object holding 10
y = x           # y is a second label on the SAME object
y = 20          # y moves to a different object; x is unchanged
```

## 3. Names, objects, and references
Every Python object has:
- an **identity** (roughly its address), shown by `id(obj)`
- a **type**, shown by `type(obj)`
- a **value**

Assignment never copies an object. It binds a name to an object.
See `memory_references.py`.

## 4. Mutable vs immutable
- **Immutable** (cannot change in place): `int`, `float`, `bool`, `str`, `tuple`, `frozenset`. "Changing" one creates a new object.
- **Mutable** (can change in place): `list`, `dict`, `set`, most user-defined classes. All names pointing at the object see the change.

This is the source of the most common beginner bug:
```py
a = [1, 2, 3]
b = a          # same list, not a copy
b.append(4)
print(a)       # [1, 2, 3, 4]
```
See `memory_mutability.py`.

## 5. Copying
- `b = a` shares the object.
- `a.copy()` or `a[:]` makes a **shallow copy**: a new outer container whose items are the same objects.
- `copy.deepcopy(a)` makes a **deep copy**: everything is duplicated recursively.

See `memory_copy.py`.

## 6. Object size
Python objects are bigger than their C++ equivalents because they carry a header (reference count and type pointer). `sys.getsizeof(10)` is about 28 bytes, versus 4 for a C++ `int`. This is the trade-off for flexibility, and one reason NumPy (section 19) exists: it stores raw, C-style typed arrays.
See `memory_size.py`.

## 7. Garbage collection
Python counts how many names/containers refer to each object (its **reference count**). When the count reaches 0, the memory is freed immediately. A separate garbage collector finds objects that only refer to each other (cycles). You do not call `delete`.
See `memory_gc.py`.

## 8. Scope and the stack
Names created inside a function live in that function's local namespace and disappear when it returns. Objects survive only while something still refers to them. See also [Functions](../11-functions/).

## 9. Small-integer caching and interning
CPython reuses some objects as an optimisation: integers from -5 to 256 and many short strings. This is an implementation detail. Never use `is` to compare values; use `==`. Use `is` only for `None` (`x is None`).

## Key takeaways
1. A Python variable is a name bound to an object, not a box holding a value.
2. Assignment copies the reference, not the object.
3. Mutable objects can change through any name that refers to them.
4. `==` compares values, `is` compares identity.
5. Python frees memory for you, but you still decide how many references to keep alive.

## Exercises
1. Predict the output of `memory_references.py` before running it, then check.
2. Create a list of lists with `[[0] * 3] * 3`. Change one cell. Explain what happens, then fix it with a list comprehension.
3. Write a function `add_item(item, items=[])` and call it twice. Explain the result and fix it with `None`.
4. Compare `sys.getsizeof` for a list of 1,000 ints with a `numpy` array of 1,000 ints.
