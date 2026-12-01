# CPU Cache and Memory Layout
This lesson explains why NumPy is fast, and why *how* you walk through data matters as much as *what* you compute.

## The speed gap
A CPU can run several instructions in the time one trip to RAM takes. To hide this gap, processors keep recently used data in small, fast memories called **caches**.
```
CPU registers   ~ fewest bytes, fastest
L1 cache        ~ tens of KB
L2 cache        ~ hundreds of KB to a few MB
L3 cache        ~ many MB, shared by cores
RAM             ~ GBs, much slower
```
Each level is bigger and slower than the one above. Exact sizes vary between processors.

## Cache lines
RAM is not read one byte at a time. The CPU loads a whole **cache line** (typically 64 bytes) at once. If your next value is in the same line, it is already in the cache. If it is far away, the CPU waits for another trip to RAM (a **cache miss**).

So:
- Reading neighbouring memory in order is fast (**spatial locality**).
- Reusing the same data soon after is fast (**temporal locality**).
- Jumping around in memory is slow.

The CPU also **prefetches**: when it sees you reading sequentially, it loads the next lines before you ask.

## Why Python lists are not cache friendly
A list holds pointers (see `01-python/memory.md`). Each pointer leads to an int object that may be anywhere on the heap. Summing a list follows a pointer for every item.

A NumPy array holds the raw numbers side by side, the way a C++ `std::vector<double>` does. Eight 8-byte numbers share one cache line. NumPy also runs its loop in C, which is the bigger part of its speed advantage over a Python `for` loop.

## Row order matters
NumPy stores a 2D array row after row ("C order"). Neighbours along a row are neighbours in memory. Neighbours down a column are a whole row apart.
```
memory:  [r0c0 r0c1 r0c2 r0c3][r1c0 r1c1 r1c2 r1c3][r2c0 ...
step along a row:    8 bytes   (same cache line)
step down a column:  32 bytes here, or 32,000 bytes for 4000 columns
```
`array.strides` shows these step sizes in bytes. Summing a 4000 x 4000 array by rows was about 5 times faster than by columns in a test on one laptop. The arithmetic is identical. Only the memory access order differs.

C++ has the same rule: loop over the last index in the innermost loop of a 2D array.

## Practical advice
1. Prefer NumPy or pandas operations over Python loops for numeric data.
2. Access data in the order it is stored.
3. Keep related data together instead of scattering it across many small objects.
4. Measure before optimising. Use `time.perf_counter` or `timeit`.

## Key takeaways
1. RAM is slow compared with the CPU, so caches hide the delay.
2. Memory arrives in cache lines, so sequential access wins.
3. Lists store pointers, arrays store values.
4. Loop order over a 2D array can change the run time several times over.

## Exercises
1. Run `cache_locality.py` and compare the row and column timings. Try `SIZE = 1000` and `SIZE = 8000`. Does the gap change?
2. Check `grid.strides` for `grid.T` (the transpose). What does that tell you about transposing: does it copy the data?
3. Write the same row-by-row and column-by-column sums with plain nested Python lists. Is the gap as large? Why or why not?
