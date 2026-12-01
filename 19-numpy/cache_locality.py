"""
CPU cache and memory layout
The CPU is much faster than RAM, so it keeps recently used memory in a small,
fast cache. It loads memory in chunks (cache lines, usually 64 bytes), so
reading neighbouring values is cheap and jumping around is expensive.
Timings depend on your machine. The ORDER of the results is what matters.
"""
import time
import numpy as np

def timed(label, func):
    start = time.perf_counter()
    result = func()
    print(f'{label:<34} {time.perf_counter() - start:.4f}s')
    return result

# 1. A list of pointers versus contiguous numbers
# Most of this gap is the Python loop versus a C loop. Contiguous storage also
# lets the CPU read ahead, but memory layout is only part of the difference.
N = 2_000_000
as_list = list(range(N))
as_numpy = np.arange(N, dtype=np.int64)    # 8-byte ints side by side in memory
print('Summing', N, 'integers')
timed('Python list (pointers to objects)', lambda: sum(as_list))
timed('NumPy array (contiguous, C loop)', lambda: as_numpy.sum())

# 2. Same data, different walking order
# NumPy stores a 2D array row after row (C order). Walking along a row reads
# neighbouring memory. Walking down a column jumps a whole row each step.
SIZE = 4000
grid = np.ones((SIZE, SIZE), dtype=np.float64)     # 128 MB
print(f'\n{SIZE}x{SIZE} array, strides in bytes (row step, column step): {grid.strides}')

def sum_by_rows():
    return sum(grid[i, :].sum() for i in range(SIZE))      # contiguous reads

def sum_by_columns():
    return sum(grid[:, j].sum() for j in range(SIZE))      # jumps of 32,000 bytes

timed('sum row by row (cache friendly)', sum_by_rows)
timed('sum column by column (strided)', sum_by_columns)

# 3. The same idea with a copy that is laid out column by column
fortran = np.asfortranarray(grid)
print('Fortran-order strides:', fortran.strides)
timed('Fortran layout, column by column', lambda: sum(fortran[:, j].sum() for j in range(SIZE)))
