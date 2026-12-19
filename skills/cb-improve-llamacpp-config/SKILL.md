---
name: cb-improve-llamacpp-config
description: Benchmark and tune one local llama.cpp model to maximize generation tokens per second within the user's context, memory, and answer-quality requirements. Use when configuring a new GGUF model, tuning a llama-server INI preset, or investigating slow llama.cpp inference.
license: MIT
compatibility: Requires local file and process access and an installed llama.cpp build on the inference host. Use an HTTP client for server tests and web access for model cards when available.
---

# Improve llama.cpp Configuration

Run the benchmarks yourself. Find the fastest **measured** configuration that meets the user's workload and passes the quality checks. Keep the active configuration read-only until the user approves an exact change.

## Phase 1: Gather inputs and plan

1. Ask for the missing answers together. Reuse answers and paths the user has already supplied.
   - **Profile:** Long coding sessions, casual chat, or another workload? Ask about typical and peak conversation length, answer length, simultaneous requests, and features such as tools or vision when relevant.
   - **Installation:** Where is `llama-server` (or its wrapper, container, or service), and how is it started?
   - **Configuration:** Where is the active preset or launch config? Which exact model section or alias should be tuned?
   - **Hardware:** What CPU, GPU(s), VRAM or unified memory, RAM, and OS run inference? For incomplete answers, inspect that host read-only first. Look up only still-missing hardware facts in vendor documentation; online specs cannot tell you the actual free memory, device visibility, or host limits. Ask if a locally verifiable fact remains essential and unavailable.
   - **Model:** What exact model and GGUF quantization? Is it downloaded and where? Ask for its card (preferably Hugging Face), the GGUF source and, if relevant, shards, multimodal projector, or draft weights. If weights are missing, confirm the artifact and destination before downloading.
2. Read [discovery and sources](references/discovery.md). Resolve the deployed build, the effective settings (including inheritance and overrides), the local model files, and the card's supported context, recommended generation settings, and caveats.
3. Set a context goal and a memory reserve from the profile. For long coding sessions, plan to find the largest **stable, usable per-request context** the model and hardware can support with room for replies and other applications. For casual use, start with the smallest context that covers the workload with headroom. For concurrent use, define both the per-request goal and simultaneous load. Respect model limits and verify the actual available context under load.
4. Read the [benchmark protocol](references/benchmark.md). Define the baseline, candidate search order, time budget, representative prompts and quality criteria before running. For a new model with no existing preset, use a clearly labeled reference baseline from the model card and the build's defaults. If the existing preset cannot run, record the failure; if you continue with a working reference, label it separately and do not claim a speedup over the failed preset.

**Ready to test:** The exact target and runtime, context goal, baseline, quality checks, and an isolated way to run them are known. If a necessary capability is missing, report the blocker instead of guessing results.

## Phase 2: Benchmark and iterate

1. Read [preset handling](references/presets.md) before constructing configs; use the [INI template](references/model-preset.ini) for a new model block. Create a private run directory in a user-writable location that survives reboot, outside the live configuration directory and source control. Start `results.md` there and give the user its path for resuming.
2. Benchmark the baseline first. For each candidate, change one setting or one required group of settings in a staged configuration, launch llama.cpp with it, and record the result. Use the same workload and measurement protocol for candidates and baseline. Stop an unstable run and record why it failed before trying the next safe candidate.
3. Use each result to choose the next test. Search plausible settings broadly enough to identify the bottleneck, refine around the best values, and retest the finalists alongside the baseline. Verify the exact combined configuration, including a representative long-context request when the context goal is high.
4. If interrupted, use `results.md` to recover the last completed run and resume the next pending test. Recheck the build, model, live configuration fingerprint, and measurement conditions; if they changed materially, rebaseline before comparing new numbers. Treat an in-progress entry without a result as interrupted, and retry it under a new run ID.

**Ready to decide:** Each attempted configuration has a recorded result, any recommended configuration passes the context, memory, and quality checks, and any claimed speedup over the baseline is reproducible. State the tested range and any limits rather than claiming a universal optimum.

## Phase 3: Decide, apply, and clean up

1. Stop benchmark processes before presenting the verdict. Give the user the baseline and best candidate's generation tokens/s and percentage change when comparable, supporting latency or prompt-processing results, effective context, peak memory, and quality outcome. Say which cases the quality claim covers.
2. If the existing setting already meets the goal and no candidate measurably improves it, keep the file byte-for-byte unchanged. If a candidate wins, show the exact target-section diff and ask whether to apply it. While awaiting the answer, keep the journal and the files required to apply or resume the run.
3. Apply only after explicit approval and follow the [write and verification procedure](references/presets.md). If the user declines, leave the original intact. If verification fails, preserve the original or roll back the approved write as described in the procedure; record the blocker in the journal.
4. After the decision is resolved and verification is complete, give the final outcome in the conversation and remove the run's staged configs, private backup, logs, prompts, and `results.md`. On explicit cancellation, stop owned processes and remove the run artifacts; on interruption or unresolved verification, keep only the files needed to resume and report their location. Leave the user's models and other files in place.
