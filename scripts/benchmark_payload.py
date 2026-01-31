import json
import time
import sys
from saka.orchestrator.payload_utils import prepare_sentinel_payload, MAX_HISTORY_POINTS
from saka.shared.models import AnalysisRequest

def benchmark():
    print(f"Current MAX_HISTORY_POINTS: {MAX_HISTORY_POINTS}")

    # Test cases: number of historical points
    history_sizes = [500, 1000, 2000, 5000]

    print(f"{'History Size':<15} | {'Payload Size (bytes)':<20} | {'Time (ms)':<10}")
    print("-" * 50)

    for size in history_sizes:
        # Create dummy data
        historical_prices = [100.0 + i for i in range(size)]
        request = AnalysisRequest(asset="BTC/USD", historical_prices=historical_prices)

        start_time = time.time()
        payload = prepare_sentinel_payload(request)
        end_time = time.time()

        # Measure JSON payload size
        json_payload = json.dumps(payload)
        payload_size = len(json_payload.encode('utf-8'))

        duration_ms = (end_time - start_time) * 1000

        print(f"{size:<15} | {payload_size:<20} | {duration_ms:.4f}")

if __name__ == "__main__":
    benchmark()
