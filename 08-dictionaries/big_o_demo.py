"""
Measuring growth: Big-O in practice
Times depend on your machine. Compare how they change when N changes.
"""
import time
from collections import deque


def timed(label, func):
    start = time.perf_counter()
    result = func()
    print(f'{label:<46} {time.perf_counter() - start:.4f}s')
    return result


N = 20_000

# 1. Membership: list O(n) versus set O(1)
items_list = list(range(N))
items_set = set(items_list)
missing = list(range(N, N + 2000))     # worst case: values that are not there
print(f'1. Looking up {len(missing)} missing values in {N} items')
timed('   in list  (scans everything, O(n) each)', lambda: [x in items_list for x in missing])
timed('   in set   (hash lookup, O(1) each)', lambda: [x in items_set for x in missing])

# 2. Finding duplicates: O(n^2) versus O(n)
def has_dup_slow(items):
    for i, a in enumerate(items):
        if a in items[i + 1:]:
            return True
    return False

def has_dup_fast(items):
    seen = set()
    for a in items:
        if a in seen:
            return True
        seen.add(a)
    return False

no_dups = list(range(5000))
print('\n2. Duplicate check, 5000 unique items (worst case)')
timed('   nested scan, O(n^2)', lambda: has_dup_slow(no_dups))
timed('   set of seen items, O(n)', lambda: has_dup_fast(no_dups))

# 3. Removing from the front: list O(n) versus deque O(1)
M = 100_000
print(f'\n3. Removing {M} items from the front')
def drain_list():
    data = list(range(M))
    while data:
        data.pop(0)               # shifts every remaining item

def drain_deque():
    data = deque(range(M))
    while data:
        data.popleft()            # no shifting

timed('   list.pop(0), O(n) each', drain_list)
timed('   deque.popleft(), O(1) each', drain_deque)

# 4. Growth check: doubling the input
print('\n4. Doubling the input size')
def linear(n):
    return sum(range(n))

def quadratic(n):
    count = 0
    for i in range(n):
        for j in range(n):
            count += 1
    return count

for n in (500, 1000, 2000):
    t1 = time.perf_counter(); linear(n * 1000); t_lin = time.perf_counter() - t1
    t2 = time.perf_counter(); quadratic(n); t_quad = time.perf_counter() - t2
    print(f'   n={n:<5} linear (n*1000) {t_lin:.4f}s | quadratic {t_quad:.4f}s')

# 5. Dictionary lookup stays flat as the dict grows
print('\n5. Dictionary lookup time versus size')
for size in (1_000, 100_000, 1_000_000):
    d = {i: i for i in range(size)}
    start = time.perf_counter()
    for _ in range(100_000):
        d[size - 1]
    print(f'   {size:>9} keys: {time.perf_counter() - start:.4f}s for 100,000 lookups')
