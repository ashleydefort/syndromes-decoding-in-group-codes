import time
import tracemalloc

def benchmark_function(func, *args, repetitions=3, **kwargs):

    execution_times = []
    peak_memories = []

    result = None

    for _ in range(repetitions):

        tracemalloc.start()

        start = time.perf_counter()

        result = func(*args, **kwargs)

        end = time.perf_counter()

        _, peak = tracemalloc.get_traced_memory()

        tracemalloc.stop()

        execution_times.append(end - start)
        peak_memories.append(peak / (1024 * 1024))

    return {
        "result": result,
        "avg_time": sum(execution_times) / repetitions,
        "avg_memory_MB": sum(peak_memories) / repetitions,
        "runs": repetitions
    }