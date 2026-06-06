import pytest
from saka.shared.models import AnalysisRequest
from saka.orchestrator.payload_utils import (
    prepare_sentinel_payload,
    prepare_cronos_payload,
    prepare_orion_payload,
    SENTINEL_MAX_HISTORY,
    CRONOS_MAX_HISTORY,
    MAX_HISTORY_POINTS
)

def test_prepare_sentinel_payload_truncation():
    # Create a request with more than SENTINEL_MAX_HISTORY
    long_history = [1.0] * (SENTINEL_MAX_HISTORY + 100)
    request = AnalysisRequest(asset="BTC/USD", historical_prices=long_history)

    payload = prepare_sentinel_payload(request)

    assert len(payload["historical_prices"]) == SENTINEL_MAX_HISTORY
    # Verify it's the last N points
    assert payload["historical_prices"] == long_history[-SENTINEL_MAX_HISTORY:]

def test_prepare_sentinel_payload_no_truncation_needed():
    short_history = [1.0] * 100
    request = AnalysisRequest(asset="BTC/USD", historical_prices=short_history)

    payload = prepare_sentinel_payload(request)

    assert len(payload["historical_prices"]) == 100
    assert payload["historical_prices"] == short_history

def test_prepare_cronos_payload_truncation():
    # Create a request with more than CRONOS_MAX_HISTORY
    long_history = [1.0] * (CRONOS_MAX_HISTORY + 50)
    request = AnalysisRequest(asset="ETH/USD", historical_prices=long_history)

    payload = prepare_cronos_payload(request)

    assert len(payload["historical_prices"]) == CRONOS_MAX_HISTORY
    assert payload["historical_prices"] == long_history[-CRONOS_MAX_HISTORY:]

def test_prepare_orion_payload_removes_history():
    history = [1.0] * 100
    request = AnalysisRequest(asset="SOL/USD", historical_prices=history)

    payload = prepare_orion_payload(request)

    # Ensure historical_prices key is not present
    assert "historical_prices" not in payload
    assert payload["asset"] == "SOL/USD"

def test_payload_utils_handle_none_history():
    request = AnalysisRequest(asset="BTC/USD", historical_prices=None)

    sentinel_payload = prepare_sentinel_payload(request)
    assert sentinel_payload["historical_prices"] is None

    cronos_payload = prepare_cronos_payload(request)
    assert cronos_payload["historical_prices"] is None

    orion_payload = prepare_orion_payload(request)
    assert "historical_prices" not in orion_payload
