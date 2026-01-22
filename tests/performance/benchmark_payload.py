import time
import json
import os
import sys

# Assume PYTHONPATH is set correctly
from saka.shared.models import AnalysisRequest
from saka.orchestrator.payload_utils import prepare_optimized_payloads

def benchmark():
    # Create a large request
    history_size = 5000
    prices = [100.0 + i * 0.1 for i in range(history_size)]
    request = AnalysisRequest(asset="BTC/USD", historical_prices=prices)

    print(f"Original History Size: {len(request.historical_prices)}")

    # 1. Full Payload (Old Behavior simulation)
    start_time = time.time()
    # Simulate old behavior: copying request 3 times
    full_payload = request.model_dump()
    json_full = json.dumps(full_payload)
    end_time = time.time()

    full_size = len(json_full)
    full_time = (end_time - start_time) * 1000

    print(f"\n[Baseline] Full Payload sent to 3 agents:")
    print(f"Size per request: {full_size / 1024:.2f} KB")
    print(f"Total Size (3 agents): {full_size * 3 / 1024:.2f} KB")
    print(f"Serialization Time (approx): {full_time:.4f} ms")

    # 2. Optimized Payloads (New Behavior)
    start_time = time.time()

    technical_payload, macro_payload = prepare_optimized_payloads(request)

    json_technical = json.dumps(technical_payload)
    json_macro = json.dumps(macro_payload)

    end_time = time.time()

    tech_size = len(json_technical)
    macro_size = len(json_macro)
    total_opt_size = (tech_size * 2) + macro_size # 2 technical agents, 1 macro agent
    opt_time = (end_time - start_time) * 1000

    print(f"\n[Optimized] Payloads:")
    print(f"Technical Payload Size: {tech_size / 1024:.2f} KB")
    print(f"Macro Payload Size: {macro_size / 1024:.2f} KB")
    print(f"Total Size (3 agents): {total_opt_size / 1024:.2f} KB")
    print(f"Preparation + Serialization Time: {opt_time:.4f} ms")

    # Impact
    size_reduction = 1 - (total_opt_size / (full_size * 3))
    print(f"\nIMPACT:")
    print(f"Network Payload Reduction: {size_reduction:.2%} ({ (full_size * 3 - total_opt_size) / 1024:.2f} KB saved per cycle)")

if __name__ == "__main__":
    benchmark()
