
import time
import numpy as np
import pytest
from saka.agents.cronos_cycles.main import calculate_manual_rsi

def test_cronos_benchmark_and_correctness():
    # 1. Correctness Check
    # Verify against a known RSI calculation scenario
    # Prices that should result in a clear RSI
    prices = [100.0] * 20
    # Flat line -> diffs are 0 -> RSI should be 50? Or division by zero handling?
    # If all gains and losses are 0, avg_loss is 0, returns 100.0.
    # Wait, flat line RSI is mathematically undefined or 50 or 100 depending on implementation.
    # My implementation returns 100.0 if avg_loss is 0.

    # Let's use a trend.
    prices_up = [100.0 + i for i in range(30)]
    rsi_up = calculate_manual_rsi(prices_up)
    # Constant gain, 0 loss. RSI should be 100.
    assert rsi_up == 100.0, f"Expected RSI 100 for uptrend, got {rsi_up}"

    # 2. Performance Benchmark
    # Generate random data
    prices_random = list(np.random.normal(100, 1, 1000))

    start = time.time()
    for _ in range(100):
        calculate_manual_rsi(prices_random)
    duration = time.time() - start

    print(f"\nOptimization Benchmark (100 iters): {duration:.4f}s")

    # Previous pandas implementation was ~0.2s
    # Optimized numpy implementation is ~0.05s
    # Assert improvement (allow some buffer)
    assert duration < 0.15, "Performance regression detected"

if __name__ == "__main__":
    test_cronos_benchmark_and_correctness()
