from multiprocessing import cpu_count, Process
import os
import sys

def worker(i):
    try:
        # On Linux: determine CPU core (optional)
        import ctypes
        libc = ctypes.CDLL("libc.so.6")
        cpu = libc.sched_getcpu()
        print(f"Hello world, core {i} (pid {os.getpid()}) on CPU {cpu}")
    except Exception:
        print(f"Hello world, core {i}")

if __name__ == "__main__":
    n = cpu_count()
    procs = []
    for i in range(n):
        p = Process(target=worker, args=(i,))
        p.start()
        procs.append(p)
    for p in procs:
        p.join()
