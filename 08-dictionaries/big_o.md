# How Fast Is My Code? (Big-O)
Two programs can give the same answer and differ enormously in time. **Big-O notation** describes how the work grows as the input grows. It lets you choose the right data structure before you write the code, which is the reason lists, sets and dictionaries exist side by side.

## The idea
Count the steps as a function of input size `n`, ignore constants, and keep the fastest-growing term.
| Notation | Name | Example | 1,000 items | 1,000,000 items |
|---|---|---|---|---|
| O(1) | constant | dictionary lookup, `list.append` | 1 step | 1 step |
| O(log n) | logarithmic | binary search | about 10 | about 20 |
| O(n) | linear | `x in list`, `sum(list)` | 1,000 | 1,000,000 |
| O(n log n) | linearithmic | `sorted(list)` | about 10,000 | about 20,000,000 |
| O(n²) | quadratic | nested loops over the same list | 1,000,000 | 1,000,000,000,000 |

Suppose a program takes one second for 1,000 items. At 1,000,000 items an O(n²) version takes about 11 days, an O(n) version about 17 minutes, and an O(1) version still one second.

## Reading code
```py
def first(items):          # O(1): one step whatever the size
    return items[0]

def total(items):          # O(n): one pass
    t = 0
    for x in items:
        t += x
    return t

def has_pair(items):       # O(n^2): a loop inside a loop
    for a in items:
        for b in items:
            if a + b == 10:
                return True
    return False
```
Rules of thumb: one loop over the data is O(n). A loop inside a loop is O(n²). Halving the problem each step is O(log n). Constants do not matter: 3n and 100n are both O(n).

## Costs of Python's built-in operations
| Operation | list | set / dict | Notes |
|---|---|---|---|
| `x in c` | O(n) | **O(1)** average | Sets and dicts use a hash table |
| `c[i]` / `d[key]` | O(1) | O(1) | |
| append / add | O(1) | O(1) | list append is amortised O(1) |
| insert or delete at the front | O(n) | n/a | Every item has to shift. Use `collections.deque` |
| `list.pop()` (end) | O(1) | n/a | `pop(0)` is O(n) |
| `len(c)` | O(1) | O(1) | Python stores the length |
| sort | O(n log n) | n/a | |
| copy | O(n) | O(n) | |

### Why sets and dicts are O(1)
They store items in a **hash table**. A hash function turns a key into a number, and the number says which slot (a position in memory) to look in. The lookup jumps straight to the slot instead of scanning, like going to the right drawer instead of opening them all. This is why keys must be **hashable** (immutable): a list cannot be a dictionary key because its hash would change when it changes. See `01-python/memory.md` for mutability.

The price is memory: a hash table keeps spare empty slots, so a set uses more memory than a list of the same items.

## Space matters too
Big-O also describes memory. Building a set of `n` items costs O(n) extra space. Sometimes you trade memory for time, as in the set-based duplicate check below.

## Practical examples
Finding duplicates:
```py
# O(n^2): for each item, scan the rest
def has_dup_slow(items):
    for i, a in enumerate(items):
        if a in items[i + 1:]:
            return True
    return False

# O(n): remember what you have seen in a set
def has_dup_fast(items):
    seen = set()
    for a in items:
        if a in seen:
            return True
        seen.add(a)
    return False
```
Run `big_o_demo.py` to measure these on your machine.

## Key takeaways
1. Big-O describes growth, not exact time.
2. Membership tests on a list are O(n). On a set or dict they are O(1).
3. A loop inside a loop over the same data is usually O(n²), which stops being usable around a few hundred thousand items.
4. Choose the structure that makes your most frequent operation cheap.
5. Measure before optimising. For small `n` the constants can matter more than the growth.

## Exercises
1. Run `big_o_demo.py`. Double `N` and see which timings double (O(n)), which quadruple (O(n²)) and which stay flat (O(1)).
2. What is the Big-O of `sum(x * x for x in items if x % 2 == 0)`? Of `sorted(items)[0]`? How would you do the second in O(n)?
3. Write `two_sum(items, target)` that returns True if two different items add to `target`. First in O(n²), then in O(n) with a set.
4. Why can a tuple be a dictionary key but a list cannot?
