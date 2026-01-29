## 2024-05-22 - Sentinel Volatility Truncation
**Learning:** Even simple numpy calculations can become bottlenecks with large datasets. Sentinel's volatility calculation was O(N) on full history, which is unnecessary for a short-term risk metric.
**Action:** Always verify if historical data analysis requires the full history or just a recent window. Truncating input data for O(1) complexity on "streaming" logic is a high-impact pattern.

## 2024-05-22 - Orchestrator Payload Optimization
**Learning:** Sending full historical datasets (e.g., 5000+ points) to agents that only need recent history (or none) wastes significant bandwidth and serialization time.
**Action:** Use tailored payload preparation functions (like `prepare_sentinel_payload`) to truncate or exclude data *before* transmission. Using `model_dump(exclude={...})` prevents copying the large dataset before modification.

## 2024-05-23 - Orchestrator Payload Tuning
**Learning:** Initial truncation limits (2000) were overly conservative. By analyzing the exact needs of downstream agents (Sentinel needs 500, Cronos needs ~500), we can tighten the truncation to 550, further reducing payload size by ~72% without affecting correctness.
**Action:** Don't just truncate; tune the truncation limit to the actual downstream requirement + a small safety buffer.
