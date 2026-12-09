# Benchmark protocol

## Isolate the workload

- Use the deployed llama.cpp build. Start a test process or router whose lifetime you control, on loopback with an unused port. Use the effective model settings from the launch config and the [preset procedure](presets.md), with only the changes needed for isolation. Avoid inheriting production-only integrations, routes, or on-disk state. Ensure only the intended model is loaded in the test instance. If the agent itself depends on the active server, keep that server available and account for its resource use. If insufficient memory remains or the workload cannot be reproduced without downtime, ask for a test window rather than stopping the user's service.
- Use bounded startup and request timeouts and monitor RAM or unified memory, GPU memory, swapping or memory pressure, and thermal throttling when available. Start with memory headroom; `fit-target` is an estimate, not a reservation. Stop the test-owned process after an OOM, allocation failure, or sustained memory pressure. Check the process and its workers are gone before starting another run.

## Measure and check quality

1. Build a repeatable workload. Use short and representative prompts, including a long-context case for long sessions and a case at the expected concurrency for shared use. Fix the model and build, request texts, seed where supported, template, sampling, reasoning settings, and per-prompt output token limits. Standardize prompt reuse: measure uncached prompts for fresh prefill and test reused prefixes separately if the workload needs them. Keep loading and warm-up outside steady-state numbers and record cold-start time separately when relevant.
2. For final decisions, use actual inference through the installed server or the user's equivalent entry point. For chat models, send the same requests to `POST /v1/chat/completions`. Capture `timings.predicted_per_second` (generation) and `timings.prompt_per_second` (prompt processing) when available, plus prompt and output token counts, finish reason, end-to-end latency and, for streaming tests, latency to the first token. If timings are absent, use matching server log timings or count tokens over a measured decode interval; label end-to-end throughput separately. Compare the same metrics at the same prompt depths and concurrency. Check actual context per request from logs/properties and representative inference; a configured `ctx-size` does not prove that every slot gets that size or that the prompt was retained.
3. Score baseline responses against explicit pass criteria. For coding, run safe fixture tests for correctness; for chat, compare with expected facts and instruction-following checks. Use long-context retrieval with known facts at different positions, or validate tool-call arguments or image answers if those capabilities are required. Disqualify a candidate with a new material failure, lost capability, truncation, instability, or memory budget violation. Changes to KV precision and speculative decoding also need these checks. If no comparable quality evidence exists, report speed only and withhold a winning recommendation.
4. Warm up each configuration consistently. A single measured screening pass can eliminate poor candidates; for a verdict, repeat the baseline and finalists at least three times per workload where practical and report median and spread. Alternate baseline and finalist runs if conditions drift. If a difference is within observed variation, treat it as a tie. Avoid comparing a short, cached or truncated run to a complete run and calling it faster.

## Search in order

- **Context first.** Probe sensible sizes within the model and memory budget. For long sessions, increase in steps then narrow around the practical limit with the reply budget and concurrency in place; refine again if other settings free memory. For casual use, avoid allocating more than the workload needs. If the live baseline and target use different contexts, compare at a common prompt depth that fits both and separately show whether each can handle the target workload.
- **Placement and compute.** Compare supported GPU offload settings (automatic fit and explicit layer counts where appropriate), CPU generation and prompt threads, and Flash Attention. On multiple GPUs, evaluate supported splits when placement is the bottleneck. Tune `batch-size` and `ubatch-size` together when required by the build, keeping the microbatch no larger than the batch. Use applied settings and measurements to decide where to refine.
- **Memory and optional features.** If the memory or latency budget still constrains the result, test build-supported KV cache types and placement, cache reuse, loading modes, and speculative decoding only when the model, backend, and workload merit them. Measure their tradeoffs rather than adding them by default. Keep the original model weights; a different quantization of the weights is a separate comparison.
- **Select.** Among candidates that meet the profile, quality, and memory goals, rank by median generation tokens/s on the primary workload. Report prompt speed and latency tradeoffs. If the baseline also qualifies and the speed gain is within noise, keep it. If only a candidate meets the context goal, report it as a context improvement and disclose any speed cost; don't imply a measured speedup. If no candidate qualifies, show the constraint and leave the active configuration unchanged.

`llama-bench` can screen thread counts, batching and offload quickly. Its `pp`, `tg`, and `pg` tests measure prompt processing, generation, and their combination; use context depth (`-d`) if supported. Check its own `--help` for accepted flags. It uses synthetic inputs and omits tokenization and sampling time, so use the real model entry point and responses for final timing and quality.

## Write the resumable journal

Start `results.md` with the target alias, build/backend, model artifacts, hardware and available memory, model-card URLs, original config path and fingerprint, baseline ID, context/memory goals, benchmark workload, quality rubric, and test budget. Keep enough information in the run directory to replay requests and reconstruct the exact staged config, without recording credentials.

Before each launch, append a dated run ID, the baseline/parent ID, exact config changes and replay inputs (including environment overrides that affect inference), and `running`. Flush that entry before launching. Immediately append a result for each execution or repetition, including failures:

| Run / case | Effective context / slots | Prompt / generated tokens | Prefill / decode tok/s | Latency / peak RAM and VRAM | Quality | Status / reason |
| --- | --- | --- | --- | --- | --- | --- |

Use `unavailable` for an unreported metric. Close the entry with its verdict and the next planned test. Save completed entries without waiting for the entire sweep. Identify any process left by an interrupted run by its launch details before stopping it; a saved PID alone can be stale.

## Primary sources

- [llama.cpp server: endpoints and timings](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md#api-endpoints)
- [llama-bench: syntax and measurement scope](https://github.com/ggml-org/llama.cpp/tree/master/tools/llama-bench)
