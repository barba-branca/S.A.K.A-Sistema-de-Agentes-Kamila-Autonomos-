from saka.shared.models import AnalysisRequest

# Optimization: Reduced from 2000 to 550.
# Sentinel needs 500 points for volatility.
# Cronos needs ~500 points for RSI (14 periods) to stabilize.
MAX_HISTORY_POINTS = 550

def prepare_sentinel_payload(request: AnalysisRequest) -> dict:
    """
    Prepares the payload for the Sentinel agent.
    Truncates historical prices to the last 550 points to save bandwidth.
    Sentinel only needs recent volatility data (last 500 points).
    """
    # Exclude historical_prices from initial dump to avoid copying the full list
    payload = request.model_dump(exclude={"historical_prices"})

    historical_prices = request.historical_prices
    if historical_prices:
        if len(historical_prices) > MAX_HISTORY_POINTS:
            payload["historical_prices"] = historical_prices[-MAX_HISTORY_POINTS:]
        else:
            payload["historical_prices"] = historical_prices
    else:
        payload["historical_prices"] = None

    return payload

def prepare_cronos_payload(request: AnalysisRequest) -> dict:
    """
    Prepares the payload for the Cronos agent.
    Truncates historical prices to the last 550 points.
    Cronos calculates RSI which stabilizes quickly.
    """
    payload = request.model_dump(exclude={"historical_prices"})

    historical_prices = request.historical_prices
    if historical_prices:
        if len(historical_prices) > MAX_HISTORY_POINTS:
            payload["historical_prices"] = historical_prices[-MAX_HISTORY_POINTS:]
        else:
            payload["historical_prices"] = historical_prices
    else:
        payload["historical_prices"] = None

    return payload

def prepare_orion_payload(request: AnalysisRequest) -> dict:
    """
    Prepares the payload for the Orion agent.
    Orion analyzes macro events based on the asset and date, not price history.
    Removes historical prices entirely to save bandwidth.
    """
    # Exclude historical_prices entirely
    return request.model_dump(exclude={"historical_prices"})
