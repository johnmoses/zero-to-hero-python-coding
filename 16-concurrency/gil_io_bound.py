"""
GIL: I/O-bound work
A waiting thread releases the GIL, so other threads run.
time.sleep stands in for a network or disk wait.
"""
import time
from concurrent.futures import ThreadPoolExecutor

TASKS = 5

def fake_request(i):
    time.sleep(1)   # waiting, GIL released
    return i

def timed(label, func):
    start = time.perf_counter()
    func()
    print(f"{label:<10} {time.perf_counter() - start:.2f}s")

def run_serial():
    for i in range(TASKS):
        fake_request(i)

def run_threads():
    with ThreadPoolExecutor(max_workers=TASKS) as pool:
        list(pool.map(fake_request, range(TASKS)))

if __name__ == "__main__":
    timed("serial", run_serial)     # about 5s
    timed("threads", run_threads)   # about 1s
