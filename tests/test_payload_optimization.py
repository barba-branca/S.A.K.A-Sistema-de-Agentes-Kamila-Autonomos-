import pytest
from saka.orchestrator.payload_utils import optimize_payload

def test_optimize_payload_orion_removes_history():
    """Orion should not receive historical prices."""
    payload = {
        "asset": "BTC/USD",
        "historical_prices": [1.0] * 3000
    }
    optimized = optimize_payload(payload, "Orion")
    assert "historical_prices" not in optimized
    assert optimized["asset"] == "BTC/USD"

def test_optimize_payload_sentinel_truncates_history():
    """Sentinel should receive truncated history (max 2000)."""
    payload = {
        "asset": "BTC/USD",
        "historical_prices": [float(i) for i in range(3000)]
    }
    optimized = optimize_payload(payload, "Sentinel")
    assert len(optimized["historical_prices"]) == 2000
    # Should be the last 2000
    assert optimized["historical_prices"][-1] == 2999.0
    assert optimized["historical_prices"][0] == 1000.0

def test_optimize_payload_cronos_truncates_history():
    """Cronos should receive truncated history (max 2000)."""
    payload = {
        "asset": "BTC/USD",
        "historical_prices": [float(i) for i in range(3000)]
    }
    optimized = optimize_payload(payload, "Cronos")
    assert len(optimized["historical_prices"]) == 2000
    assert optimized["historical_prices"][-1] == 2999.0

def test_optimize_payload_small_history_untouched():
    """Small history should not be truncated."""
    payload = {
        "asset": "BTC/USD",
        "historical_prices": [1.0] * 100
    }
    optimized = optimize_payload(payload, "Sentinel")
    assert len(optimized["historical_prices"]) == 100

def test_optimize_payload_no_history():
    """Payload without history should be handled gracefully."""
    payload = {
        "asset": "BTC/USD",
        "historical_prices": None
    }
    optimized = optimize_payload(payload, "Orion")
    assert optimized["historical_prices"] is None

def test_optimize_payload_unknown_agent():
    """Unknown agents should receive untouched payload."""
    payload = {
        "asset": "BTC/USD",
        "historical_prices": [1.0] * 3000
    }
    optimized = optimize_payload(payload, "Unknown")
    assert len(optimized["historical_prices"]) == 3000
