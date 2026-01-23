from typing import Dict, Any, List

def optimize_payload(payload: Dict[str, Any], target_agent: str) -> Dict[str, Any]:
    """
    Optimizes the payload for specific agents to reduce network transfer size.

    Args:
        payload: The original request payload (dictionary).
        target_agent: The name of the target agent (e.g., "Sentinel", "Cronos", "Orion").

    Returns:
        A new dictionary with optimized fields (e.g., truncated historical_prices).
    """
    # Create a shallow copy to avoid modifying the original payload
    optimized = payload.copy()

    historical_prices = optimized.get("historical_prices")

    # If no historical prices, nothing to optimize regarding this field
    if not historical_prices:
        return optimized

    # Orion (Macro) doesn't need price history at all
    if target_agent == "Orion":
        optimized.pop("historical_prices", None)
        return optimized

    # Technical agents only need recent history.
    # Sentinel uses 500 periods.
    # Cronos uses max(500, period*35). Default period is 14, requiring 500 points.
    # However, to be robust against potential future changes (e.g. period=50 which needs 1750 points),
    # we use 2000 as a safe upper bound.
    if target_agent in ["Sentinel", "Cronos"]:
        limit = 2000
        if len(historical_prices) > limit:
            # Slicing creates a new list, so we don't mutate the original list in memory
            optimized["historical_prices"] = historical_prices[-limit:]

    return optimized
