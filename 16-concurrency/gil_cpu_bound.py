"""
GIL: CPU-bound work
Threads do not run Python code in parallel. Processes do.
"""
import os
import time
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

WORKERS = 4
N = 10_000_000

def count_down(n):
    while n > 0:
        n -= 1

def run_serial():
    for _ in range(WORKERS):
        count_down(N)

def run_pool(executor_class):
    with executor_class(max_workers=WORKERS) as pool:
        list(pool.map(count_down, [N] * WORKERS))

def timed(label, func, *args):
    start = time.perf_counter()
    func(*args)
    print(f"{label:<10} {time.perf_counter() - start:.2f}s")

if __name__ == "__main__":
    print("CPU cores:", os.cpu_count(), "| workers:", WORKERS)
    timed("serial", run_serial)
    timed("threads", run_pool, ThreadPoolExecutor)      # about the same as serial
    timed("processes", run_pool, ProcessPoolExecutor)   # faster with several cores
