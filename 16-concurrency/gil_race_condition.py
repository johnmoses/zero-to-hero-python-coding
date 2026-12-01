"""
The GIL does not make your code thread-safe.
counter += 1 is really three steps: read, add, write.
If another thread runs between the read and the write, an update is lost.
Whether a switch happens there by chance depends on the Python version and
timing, so we write the steps out and yield between them to show it reliably.
"""
import threading
import time

THREADS = 4
ITERATIONS = 10_000

counter = 0
lock = threading.Lock()

def unsafe():
    global counter
    for _ in range(ITERATIONS):
        current = counter       # 1. read
        time.sleep(0)           # let another thread run (a context switch)
        counter = current + 1   # 2-3. add and write back, possibly overwriting others

def safe():
    global counter
    for _ in range(ITERATIONS):
        with lock:              # only one thread inside at a time
            current = counter
            time.sleep(0)
            counter = current + 1

def run(worker):
    global counter
    counter = 0
    threads = [threading.Thread(target=worker) for _ in range(THREADS)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return counter

if __name__ == "__main__":
    print("expected:    ", THREADS * ITERATIONS)
    print("without lock:", run(unsafe))   # lower than expected, varies per run
    print("with lock:   ", run(safe))     # always equals expected
