# The GIL and the Hardware Underneath

## The hardware
- A **CPU core** executes one stream of instructions at a time. Modern machines have several cores, so several streams can run truly in parallel.
- A **process** is a running program with its own memory. A **thread** is a stream of execution inside a process; threads of one process share its memory.
- The operating system **schedules** threads onto cores and switches between them (**context switching**). Switching is fast but not free.
- **Concurrency** means several tasks make progress during the same period (possibly on one core). **Parallelism** means several tasks run at the same instant (needs several cores).

## What is the GIL?
The **Global Interpreter Lock** is a feature of the CPython interpreter, not of the CPU. It is a mutex that lets only one thread execute Python bytecode at a time in a process.

Why it exists: CPython frees memory using reference counts (see `01-python/memory.md`). Two threads changing one count at the same moment could corrupt it. One global lock is the simple fix.

C++ has no GIL. Threads run in parallel and you protect shared data with `std::mutex` or atomics.

## Consequences
| Workload | Threads | Processes | asyncio |
|---|---|---|---|
| CPU-bound (loops, maths) | No speedup (GIL) | Speedup, one per core | No speedup |
| I/O-bound (network, disk) | Speedup (GIL released while waiting) | Works, heavier | Speedup, lightest |

- A thread releases the GIL while it waits for I/O or sleeps, so other threads run.
- Some C extensions (NumPy, for example) release the GIL during heavy computation.
- Processes each have their own interpreter and GIL, and their own memory. Data must be copied between them.

## The GIL does not prevent race conditions
`counter += 1` is several steps: read, add, write. A thread switch between steps loses updates. The GIL protects the interpreter, not your logic. Use `threading.Lock`.

## Python versions
Python 3.13 added an experimental free-threaded build without the GIL (PEP 703). The default build still has it.

## Examples (run and compare the timings)
1. `gil_cpu_bound.py`: threads vs processes on a CPU-bound task.
2. `gil_io_bound.py`: threads on an I/O-bound task.
3. `gil_race_condition.py`: lost updates, then fixed with a lock.

Timings depend on your machine and number of cores.

## Exercises
1. Run `gil_cpu_bound.py`. Change `WORKERS` to 1, 2, 4 and your core count. When does the process version stop getting faster?
2. Replace `time.sleep` in `gil_io_bound.py` with a CPU loop. What happens to the speedup?
3. Run `gil_race_condition.py` several times. Does the unsafe result change between runs? Why does the locked version always match?
