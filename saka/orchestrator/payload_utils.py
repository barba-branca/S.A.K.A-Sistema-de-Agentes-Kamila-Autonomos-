from saka.shared.models import AnalysisRequest

def prepare_optimized_payloads(request: AnalysisRequest) -> tuple[dict, dict]:
    """
    Prepares optimized payloads for agents to reduce network overhead.

    Returns:
        tuple[dict, dict]: (technical_payload, macro_payload)
        - technical_payload: For Sentinel/Cronos, history truncated to recent window.
        - macro_payload: For Orion, history removed completely.
    """
    # Using model_dump() for Pydantic V2 compatibility and performance
    # If using Pydantic V1, this would be .dict()
    base_data = request.model_dump(exclude={'historical_prices'})

    # 1. Technical Payload (Sentinel, Cronos)
    # They need ~500 data points. We send 600 to be safe.
    TRUNCATION_LIMIT = 600
    if request.historical_prices:
        if len(request.historical_prices) > TRUNCATION_LIMIT:
            recent_prices = request.historical_prices[-TRUNCATION_LIMIT:]
        else:
            recent_prices = request.historical_prices
    else:
        recent_prices = []

    technical_payload = base_data.copy()
    technical_payload['historical_prices'] = recent_prices

    # 2. Macro Payload (Orion)
    # Orion doesn't use historical prices
    macro_payload = base_data.copy()
    macro_payload['historical_prices'] = []

    return technical_payload, macro_payload
