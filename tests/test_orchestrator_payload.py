import pytest
from saka.shared.models import AnalysisRequest
from saka.orchestrator.payload_utils import prepare_optimized_payloads

def test_payload_truncation_large_history():
    """Verify that history is truncated for large datasets."""
    # Create request with 1000 items
    history = [float(i) for i in range(1000)]
    request = AnalysisRequest(asset="BTC/USD", historical_prices=history)

    tech_payload, macro_payload = prepare_optimized_payloads(request)

    # Technical payload should be truncated to 600
    assert len(tech_payload['historical_prices']) == 600
    # Should be the *last* 600 items
    assert tech_payload['historical_prices'][-1] == 999.0
    assert tech_payload['historical_prices'][0] == 400.0

    # Macro payload should have empty history
    assert len(macro_payload['historical_prices']) == 0
    assert macro_payload['asset'] == "BTC/USD"

def test_payload_no_truncation_small_history():
    """Verify that small history is preserved."""
    # Create request with 100 items
    history = [float(i) for i in range(100)]
    request = AnalysisRequest(asset="BTC/USD", historical_prices=history)

    tech_payload, macro_payload = prepare_optimized_payloads(request)

    # Technical payload should have all 100 items
    assert len(tech_payload['historical_prices']) == 100

    # Macro payload should still be empty
    assert len(macro_payload['historical_prices']) == 0

def test_payload_no_history():
    """Verify handling of no history."""
    request = AnalysisRequest(asset="BTC/USD", historical_prices=None)

    tech_payload, macro_payload = prepare_optimized_payloads(request)

    assert tech_payload['historical_prices'] == []
    assert macro_payload['historical_prices'] == []
