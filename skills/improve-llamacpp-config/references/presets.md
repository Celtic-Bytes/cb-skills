# Stage and apply a model preset

## Scope and parser rules

For a native llama.cpp router, use the [model block template](model-preset.ini) for new sections. Put provenance comments inside the new section. Add only the model path and settings relevant to the installed build, card, and measured winner; placeholders and commented options are illustrative, not defaults. For wrapper-specific configurations, verify the wrapper's syntax and how it passes options to llama.cpp before staging a change.

Resolve the exact section and the active file (including any symlink). Preserve the preamble, `[*]`, all other sections, and adjoining comments byte-for-byte. Within the target section, edit the existing active key's value in place, retaining its spelling, whitespace, and complete inline comment. For example:

```ini
lazy-mode = on ; Keep this comment intact.
```

Changing the setting to `auto` replaces only `on`. Keep `;` and `#` comment prefixes and preserve dormant keys; add a separate active key when needed. Inspect aliases before adding a key, since `c`, `ctx-size`, and `LLAMA_ARG_CTX_SIZE` can name the same option. If duplicate sections or aliases make the effective value ambiguous, resolve that ambiguity against the actual parser and logs before editing. Native upstream treats `;` and `#` as comment delimiters in values; don't assume quotes will escape them. Preserve the file's encoding and line endings, and avoid parsers that serialize the entire INI.

## Stage and validate

1. Keep a byte-for-byte snapshot of the active file in the private run directory. For isolated tests, use a temporary preset with the preamble, inherited model settings and target section. Exclude unrelated entries and startup loaders from the test instance; keep the deployed working directory or resolve relative paths using that directory. Check all launch arguments and inherited settings for unwanted model loads, shared writes, and options that mask a candidate. If there is no INI yet, build the test preset separately and confirm the intended save location before proposing a new file.
2. With native router mode (if supported by the installed version), start `llama-server --models-preset <staged.ini> --host 127.0.0.1 --port <unused-port>` with matching inference flags. For builds with explicit loading, send `POST /models/load` with `{"model":"<alias>"}`. A healthy router or successful load response may precede worker readiness. Wait until the target is `loaded` in `GET /models` (or its logs show readiness on older builds), then issue a real inference request to the exact alias. Confirm the settings were accepted and applied. If router mode is unavailable, test the equivalent single-model CLI launch only if you can reproduce the effective settings, and disclose any configuration path you cannot validate.
3. For the proposed write, stage the **complete** edited file separately. Compare it to the original by bytes outside the target edits, verifying the comment suffixes and line endings on every edited line. Use the installed config loader to validate this file with startup side effects isolated where possible. If only targeted parser/launch validation was possible, disclose that limit before approval. Never send the full private INI elsewhere.

## After explicit approval

1. Re-read the active file and verify its path and fingerprint against the tested snapshot just before writing. If it changed, preserve the user's edits: rebuild the patch against the current file, revalidate or rebenchmark affected inputs, and obtain approval for any changed proposal.
2. Write the validated full file atomically with a temporary sibling and replace the resolved file, preserving permissions, ownership and applicable access metadata. Keep the private original until verification. Check the result against the approved bytes and ensure only the chosen section changed. Verify the saved configuration can load the target model and complete a smoke request in isolation. Reload a live service only if separately authorized when that could affect running sessions; otherwise report that the file is saved and distinguish it from settings currently in use.
3. If verification fails after the write, roll back to the original bytes using the same metadata-preserving approach, but only if the active file still matches what this run wrote. Report any intervening edit rather than overwriting it.

## Primary sources

- [llama.cpp server: model presets and precedence](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md#model-presets)
- [llama.cpp preset parser: `common/preset.cpp`](https://github.com/ggml-org/llama.cpp/blob/master/common/preset.cpp)
