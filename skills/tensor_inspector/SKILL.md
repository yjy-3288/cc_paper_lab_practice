---
name: tensor-inspector
description: >
  Decorator that logs shape and dtype of every torch.Tensor passing through a
  function. Triggers when the user says "check tensor shapes," "verify the
  architecture," "inspect dimensions," or when implementing Phase 3 (Core
  Extraction) of the SOP. Also useful for debugging shape mismatches.
---

# Tensor Inspector — Shape & Dtype Logger

## When to use

- User wants to verify that extracted code matches paper-described tensor shapes
- Phase 3 of `SOP_Workflow.md` (Core Extraction)
- Debugging shape mismatch errors during implementation
- User says "check the dimensions," "verify the forward pass," "inspect tensors"

## Non-negotiable defaults

- Do NOT print tensor **values** for tensors with > 10 elements (only shape/dtype)
- Do NOT modify any tensor in-place
- Do NOT add to production training loops — this is a diagnostic tool

## Workflow

1. Add `@inspect_tensors` to the function you want to trace.
2. Run the function with synthetic data from `toy_data_gen`.
3. Compare the output shapes against the paper's tensor trace table.
4. If shapes match: mark the operation as verified in `notes.md`.
5. If shapes mismatch: flag the discrepancy in the report's Bottlenecks section.

## Output contract

```
==================================================
Calling: forward
==================================================
[Inputs]
  Tensor(2×3×224×224)  dtype=torch.float32  device=cpu
[Output]
  Tensor(2×1000)  dtype=torch.float32  device=cpu
==================================================
```

## Quality bar

- Every tensor input and output of the decorated function is logged
- Nested structures (lists, dicts, tuples) are traversed up to `max_depth`
- Small tensors (≤ 10 elements) also print their values for sanity checking
