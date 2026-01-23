## 2024-05-22 - Sentinel Volatility Truncation
**Learning:** Even simple numpy calculations can become bottlenecks with large datasets. Sentinel's volatility calculation was O(N) on full history, which is unnecessary for a short-term risk metric.
**Action:** Always verify if historical data analysis requires the full history or just a recent window. Truncating input data for O(1) complexity on "streaming" logic is a high-impact pattern.

## 2024-05-25 - Orchestrator Payload Optimization
**Learning:** Sending full historical data (thousands of points) to all agents via JSON is wasteful, especially for agents that don't use it (Orion) or only need a subset (Cronos/Sentinel).
**Action:** Implemented `optimize_payload` in the Orchestrator to strip or truncate `historical_prices` based on the target agent's needs. Used a safe buffer (2000 points) to account for potential future changes in technical indicator periods.
