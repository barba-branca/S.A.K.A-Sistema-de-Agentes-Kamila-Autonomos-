## 2024-05-22 - Sentinel Volatility Truncation
**Learning:** Even simple numpy calculations can become bottlenecks with large datasets. Sentinel's volatility calculation was O(N) on full history, which is unnecessary for a short-term risk metric.
**Action:** Always verify if historical data analysis requires the full history or just a recent window. Truncating input data for O(1) complexity on "streaming" logic is a high-impact pattern.

## 2024-05-22 - Orchestrator Payload Optimization
**Learning:** Sending full historical datasets (e.g., 5000+ points) to agents that only need recent history (or none) wastes significant bandwidth and serialization time.
**Action:** Use tailored payload preparation functions (like `prepare_sentinel_payload`) to truncate or exclude data *before* transmission. Using `model_dump(exclude={...})` prevents copying the large dataset before modification.

## 2024-05-23 - Agent Payload Tailoring
**Learning:** Generic constants like `MAX_HISTORY_POINTS` often overshoot the actual needs of specific consumers (e.g., 2000 points sent when only 500 were needed), wasting bandwidth.
**Action:** Audit payload generation to ensure it matches the strict minimum requirements of the consuming service, defining specific limits per consumer if necessary.
