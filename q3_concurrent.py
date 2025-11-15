# q3_concurrent.py

import time
import threading
from typing import List, Dict

# Factorial Computation
def factorial(n: int) -> int:
    """Compute factorial iteratively (O(n))."""
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


# Worker Function for Threads
def worker(n: int, results: Dict[str, int], key: str) -> None:
    """Thread worker to compute factorial and store result."""
    results[key] = factorial(n)


# Multithreaded Execution
def run_multithread_round(numbers: List[int]) -> int:
    """Run factorial computation for given numbers concurrently."""
    results = {}
    threads = [threading.Thread(target=worker, args=(n, results, str(n))) for n in numbers]

    # Record start time (earliest start)
    t0 = time.perf_counter_ns()
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    t1 = time.perf_counter_ns()
    return t1 - t0


# Sequential Execution
def run_sequential_round(numbers: List[int]) -> int:
    """Run factorial computation sequentially."""
    t0 = time.perf_counter_ns()
    for n in numbers:
        _ = factorial(n)
    t1 = time.perf_counter_ns()
    return t1 - t0


# Experiment Function
def experiment(rounds: int = 10) -> None:
    """Run performance comparison experiment."""
    numbers = [50, 100, 200]
    mt_times = []
    seq_times = []

    print("\n" + "=" * 65)
    print("🧮 Multithreading vs Sequential Performance Experiment")
    print("=" * 65)
    print("Tasks: Compute factorial of 50, 100, and 200 for 10 rounds")
    print("-" * 65)

    for r in range(1, rounds + 1):
        t_mt = run_multithread_round(numbers)
        t_seq = run_sequential_round(numbers)
        mt_times.append(t_mt)
        seq_times.append(t_seq)

        print(f"Round {r:2d}:  🧵 Multithread = {t_mt:>12,} ns   |   🧮 Sequential = {t_seq:>12,} ns")

    avg_mt = sum(mt_times) // len(mt_times)
    avg_seq = sum(seq_times) // len(seq_times)

    print("-" * 65)
    print(f"Average 🧵 Multithread Time : {avg_mt:,} ns")
    print(f"Average 🧮 Sequential Time : {avg_seq:,} ns")
    print("=" * 65)

    # Simple comparison summary
    if avg_mt < avg_seq:
        print("✅ Multithreading was faster overall!")
    else:
        print("⚠️ Sequential execution was faster (likely due to GIL overhead).")

    print("=" * 65 + "\n")


# Main Entry Point
if __name__ == "__main__":
    experiment(rounds=10)
