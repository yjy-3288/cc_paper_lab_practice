# External Skills Registry

Single-file tools curated from GitHub. All tools must be:
- Single `.py` file or ≤ 500 lines
- Dependencies limited to `torch`, `numpy`, `matplotlib`, `graphviz`
- Reviewed for safety before inclusion

---

## Inventory

| Script | Source | Lines | Description |
|--------|--------|-------|-------------|
| `dot.py` | [szagoruyko/pytorchviz](https://github.com/szagoruyko/pytorchviz) | 190 | PyTorch autograd graph visualization using Graphviz. Produces color-coded DOT diagrams of backward computation graphs. |
| `gpu_mem_track.py` | [oldpan/PyTorch-Memory-Utils](https://github.com/oldpan/PyTorch-Memory-Utils) | 113 | GPU memory tracker that walks live tensor objects via `gc.get_objects()` and logs differential tensor allocations per call site. One bug fixed (`torch.short: 16/6 → 16/8`). |

## Selection Rationale

- **`dot.py`**: Complements `tensor_inspector.py` by visualizing the autograd graph. Useful when the paper introduces a novel backward pass or custom autograd function.
- **`gpu_mem_track.py`**: Useful for systems/HPC papers where memory footprint is a core claim. Also serves as a general sanity check that extracted code doesn't leak memory.

## Reference: nature-skills

The [nature-skills](https://github.com/Yuan1z0825/nature-skills) repository by a SJTU PhD student provides a different but complementary model: directory-based skill bundles with SKILL.md + references/ + scripts/ structure, designed for Nature-family journal production (figures, writing, citations, reviewer response). Our `skills/` directory structure is directly inspired by its modular design pattern.
