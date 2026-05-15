# Paper Reproduction Factory

An automated pipeline for extracting, verifying, and reviewing the core logic of
top-conference papers. Built around the principle: **"Understand the algorithm,
not the benchmark."**

## Directory Layout

```
paper_lab/
├── paper/              # One folder per paper (PDF + extracted code + report)
├── core/               # Shared minimal implementations (if any cross-paper logic)
├── skills/             # Reusable Python tools (PDF parsing, tensor inspection, etc.)
│   └── external/       # Curated single-file tools from GitHub
├── reports/            # LaTeX templates and compiled reviews
├── SOP_Workflow.md     # Standard operating procedure
└── .clinerules         # Agent behavioral rules
```

## Quick Start

```bash
# 1. Install dependencies
pip install pymupdf torch numpy

# 2. Place a paper PDF
mkdir -p paper/focal_loss
cp ~/Downloads/focal_loss_paper.pdf paper/focal_loss/paper.pdf

# 3. Parse the PDF
python skills/pdf_parser.py paper/focal_loss/paper.pdf 5

# 4. Follow the SOP
cat SOP_Workflow.md
```

## Skills

| Script | Purpose |
|--------|---------|
| `skills/pdf_parser.py` | Extract PDF text page-by-page with PyMuPDF |
| `skills/tensor_inspector.py` | Decorator to log tensor shapes/dtypes in any function |
| `skills/toy_data_gen.py` | Generate synthetic tensors (images, text, graphs, audio) |

## Workflow (4 Phases)

See **[SOP_Workflow.md](SOP_Workflow.md)** for the full procedure:

0. **Classification** — Determine paper type (CV/NLP/Multimodal/etc.) and select reproduction paradigm.
1. **Paginated Reading** — Extract PDF text page by page; map claims to code.
2. **Logical Mapping** — Draw data-flow diagram with tensor shapes for every operation.
3. **Core Extraction** — Write minimal runnable code using synthetic data.
4. **LaTeX Review** — Fill the template in `reports/template.tex`.

## Paper Type Paradigms

The reproduction approach varies by paper type:

- **CV** → Backbone + neck + head forward pass + loss
- **NLP** → Embedding → Transformer blocks → output head → loss
- **Multimodal** → Dual encoders + contrastive/cross-attention fusion
- **Speech/Audio** → Audio encoder → sequence model → decoder
- **RL** → Policy/value network + environment-free logic check
- **Graph/Geometric** → Message-passing layer + aggregation
- **Theory/Optimization** → Pseudocode → numpy implementation
- **Systems/HPC** → CUDA-simulated op or PyTorch quantization stub

## Recommended External Resources

These are well-known reproduction toolkits and reference repositories on GitHub:

1. **[Papers with Code — API Client](https://github.com/paperswithcode/paperswithcode-client)**
   Official Python client for the Papers with Code database. Query paper metadata,
   SOTA results, and linked implementations without scraping.

2. **[paperswithcode · awesome-reproducible-research](https://github.com/paperswithcode/awesome-reproducible-research)**
   A curated list of reproducible research papers, organized by field.
   Includes links to official implementations and third-party reproductions.

3. **[ML Reproducibility Challenge — Resources](https://github.com/reproducibility-challenge/iclr2023)** (and sister repos for NeurIPS/ICML)
   Community-driven reproduction efforts for top-conference papers.
   Great for comparing notes and seeing what others flagged as difficult.

4. **[torchinfo](https://github.com/TylerYep/torchinfo)**
   Model summary in the style of Keras' `model.summary()` for PyTorch.
   An alternative/complement to our `tensor_inspector.py` skill.

5. **[Einops](https://github.com/arogozhnikov/einops)**
   Readable tensor operations (`rearrange`, `reduce`, `repeat`).
   Many paper implementations use einops notation — understanding it helps
   when reading third-party code.

## Notes

- This factory does **not** train models to convergence or chase SOTA metrics.
  The goal is to verify the **algorithmic correctness** of paper claims.
- Each paper gets its own isolated workspace under `paper/<paper_id>/`.
  The agent only reads one paper at a time to avoid context pollution.
