import functools
import time
from pathlib import Path
from datetime import datetime

MODE = "single"
RUNS = 100
WARMUP_RUNS = 10

def single_run(func, year, day, part, *args, **kwargs):
    start = time.perf_counter()
    result = func(*args, **kwargs)
    end = time.perf_counter()
    time_ms = (end - start) * 1000

    # Write result to benchmark
    folder = Path(f"benchmarks/{year}")
    folder.mkdir(parents = True, exist_ok= True)

    file_path = folder / f"{day}_{part}.txt"
    with file_path.open("a") as file:
        file.write(f"{year}:{day}:{part} - {datetime.now()} - {time_ms:.4f} ms\n")
    print(f"Time: {time_ms:.4f} ms")
    return result

def benchmark_run(func, year, day, part, *args, **kwargs):
    total_time = 0

    for i in range(RUNS + WARMUP_RUNS):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        time_ms = (end - start) * 1000

        if i < WARMUP_RUNS: continue # Don't consider warmup runs

        total_time += time_ms
    
    print(f"Total time: {total_time:.4f} ms")
    print(f"Average time: {(total_time / RUNS):.4f} ms")

    folder = Path(f"benchmarks/{year}")
    folder.mkdir(parents = True, exist_ok = True)

    file_path = folder / "summary.txt"
    with file_path.open("a") as file:
        file.write(f"{year}:{day}:{part} - {(total_time / RUNS):.4f} ms\n")
    # TODO: Remove the old overage from the summary if a better time is submitted

def log(year, day, part):
    def logger(func):    
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            if MODE == "single":
                result = single_run(func, year, day, part, *args, **kwargs)
                return result
            elif MODE == "benchmark":
                benchmark_run(func, year, day, part, *args, **kwargs)
                return "Benchmark complete."
        return wrapper
    return logger
