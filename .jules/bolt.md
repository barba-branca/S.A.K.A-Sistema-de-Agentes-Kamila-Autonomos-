## 2024-05-22 - Sentinel Volatility Truncation
**Learning:** Even simple numpy calculations can become bottlenecks with large datasets. Sentinel's volatility calculation was O(N) on full history, which is unnecessary for a short-term risk metric.
**Action:** Always verify if historical data analysis requires the full history or just a recent window. Truncating input data for O(1) complexity on "streaming" logic is a high-impact pattern.

## 2024-05-22 - Orchestrator Payload Optimization
**Learning:** Sending full historical datasets (e.g., 5000+ points) to agents that only need recent history (or none) wastes significant bandwidth and serialization time.
**Action:** Use tailored payload preparation functions (like `prepare_sentinel_payload`) to truncate or exclude data *before* transmission. Using `model_dump(exclude={...})` prevents copying the large dataset before modification.

## 2025-02-18 - Orchestrator Agent Payload Optimization
**Learning:** Sending a default large dataset (2000 points) to agents that truncate it immediately (to ~500 points) is inefficient.
**Action:** Define specific history limits per agent in the orchestrator (e.g., `SENTINEL_MAX_HISTORY = 550`) to minimize payload size before transmission.
