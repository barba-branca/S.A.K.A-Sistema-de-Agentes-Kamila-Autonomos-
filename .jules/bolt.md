## 2024-05-22 - Sentinel Volatility Truncation
**Learning:** Even simple numpy calculations can become bottlenecks with large datasets. Sentinel's volatility calculation was O(N) on full history, which is unnecessary for a short-term risk metric.
**Action:** Always verify if historical data analysis requires the full history or just a recent window. Truncating input data for O(1) complexity on "streaming" logic is a high-impact pattern.

## 2024-05-23 - Orchestrator Payload Optimization
**Learning:** Sending full historical data to all agents is a major source of unnecessary network traffic and serialization overhead. Some agents (Orion) don't even use the data.
**Action:** Optimize payloads at the source (Orchestrator) before transmission. Create specific truncated/empty payloads based on each agent's actual data requirements. This reduced payload size by >90%.
