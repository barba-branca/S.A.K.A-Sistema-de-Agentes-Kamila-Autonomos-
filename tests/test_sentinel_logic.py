
import pytest
import numpy as np
from saka.agents.sentinel_risk.main import analyze_risk
from saka.shared.models import AnalysisRequest

@pytest.mark.asyncio
async def test_sentinel_calculation_correctness():
    # Simple increasing prices, enough to pass min check (10)
    prices = [100.0 + i for i in range(20)]
    request = AnalysisRequest(asset="TEST", historical_prices=prices)

    result = await analyze_risk(request)

    # Calculate expected manually
    np_prices = np.array(prices)
    returns = np.diff(np_prices) / np_prices[:-1]
    expected_volatility = np.std(returns)

    assert result.volatility == pytest.approx(expected_volatility, abs=1e-6)
    assert result.asset == "TEST"

@pytest.mark.asyncio
async def test_sentinel_truncation_logic():
    # Create a list with 600 items.
    # First 100 are very volatile.
    # Last 500 are stable (constant).
    # If truncation works (taking last 500), volatility should be 0.

    volatile_part = [100.0 + (i % 2) * 1000 for i in range(100)] # 100, 1100, 100, 1100...
    stable_part = [100.0] * 500
    prices = volatile_part + stable_part

    request = AnalysisRequest(asset="TEST_TRUNC", historical_prices=prices)
    result = await analyze_risk(request)

    # Volatility of constant prices is 0
    assert result.volatility == pytest.approx(0.0, abs=1e-9)
