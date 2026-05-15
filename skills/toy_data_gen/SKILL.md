---
name: toy-data-gen
description: >
  Generate synthetic random tensors for quick validation of extracted paper
  logic without real datasets. Triggers when the user says "create test data,"
  "generate synthetic input," "mock data," or when starting Phase 3 of the SOP.
  Covers images, text tokens, attention masks, tabular data, graphs, labels,
  and audio waveforms.
---

# Toy Data Generator — Synthetic Input Factory

## When to use

- User needs test inputs for extracted core code
- Phase 3 of `SOP_Workflow.md` (Core Extraction)
- User says "generate fake data," "create synthetic input," "mock batch"
- Quick smoke test: "does this forward pass run without crashing?"

## Non-negotiable defaults

- Do NOT load real datasets — this skill is for logic verification only
- Do NOT use for benchmarking or performance measurement
- Always set a seed (default: 42) for reproducibility

## Contract: Classify paper type FIRST

Before generating data, check the paper classification from Phase 0.2:

| Paper Type | Use |
|------------|-----|
| CV (image) | `random_image_batch()` |
| NLP | `random_text_tokens()` + `random_attention_mask()` |
| Multimodal | One generator per modality + combine |
| Speech/Audio | `random_audio()` |
| RL | `random_tabular()` (state vectors) |
| Graph | `random_graph()` |
| Generic classification | `random_labels()` |

## Workflow

1. Look up the paper type from `paper/<id>/notes.md`.
2. Select the appropriate generator(s) from this module.
3. Generate a batch with `batch=2` (keep it tiny for fast iteration).
4. Pass the synthetic data through the extracted core code.
5. If the forward pass succeeds with matching shapes: the extraction is structurally valid.

## Output contract

Every generator returns `torch.Tensor` objects (or tuples of tensors for `random_graph`).
All tensors use `torch.float32` unless the paper explicitly requires a different dtype.
Seeds are controlled via the `seed=` parameter (default 42).

## Quality bar

- Each generator has a clear docstring with the expected output shape
- Running `python skills/toy_data_gen/toy_data_gen.py` prints example shapes for all generators
- Generators are independent — importing one does not trigger GPU allocation
