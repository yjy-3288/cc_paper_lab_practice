# SOP: Paper Reproduction Workflow

## Phase 0 — Paper Ingestion & Classification

### Step 0.1: Register the paper
1. Place the PDF under `paper/<paper_id>/paper.pdf`.
2. Create the workspace:
   ```
   paper/<paper_id>/
   ├── paper.pdf          # Original PDF
   ├── core/              # Extracted minimal code
   ├── report/            # LaTeX review
   └── notes.md           # Work-in-progress notes
   ```

### Step 0.2: Classify the paper type
Before reading the paper, skim the title, abstract, and keywords (first 1–2 pages).
Map the paper to one of the following types — this determines the reproduction paradigm:

| Type | Sub-type | Signal Keywords | Reproduction Paradigm |
|------|----------|-----------------|-----------------------|
| **CV** | Classification / Detection / Segmentation | ImageNet, COCO, mAP, IoU, backbone, FPN | CNN/ViT forward pass + loss + post-processing (NMS, etc.) |
| **CV** | Generation / Restoration | GAN, diffusion, denoising, super-resolution, VAE | Encoder → bottleneck → decoder; schedule loop |
| **NLP** | Language Modeling / NLU | transformer, attention, BERT, GPT, perplexity, GLUE | Embedding → Transformer blocks → LM head |
| **NLP** | Sequence Generation / MT | BLEU, beam search, encoder-decoder, cross-attention | Encoder → Decoder → generation loop |
| **Multimodal** | Vision-Language | CLIP, contrastive, image-text, alignment | Dual encoders + contrastive loss / cross-attention fusion |
| **Multimodal** | Audio-Visual / Video | temporal, fusion, multi-stream, audiovisual | Multi-stream encoders + fusion module |
| **Speech / Audio** | ASR / TTS / Classification | spectrogram, mel, waveform, WER, MOS | Audio encoder → sequence model → decoder |
| **RL / Decision** | Policy / Q-Learning / MARL | reward, state, action, policy gradient, DQN | Environment loop + policy net + loss (no real env needed for logic check) |
| **Graph / Geometric** | GNN / GCN / Point Cloud | adjacency, message passing, node/edge, PointNet | Graph conv layer + aggregation + readout |
| **Theory / Optimization** | Convergence / Bound / Algorithm | theorem, lemma, convergence rate, regret | Pseudocode → numpy implementation of core update |
| **Systems / HPC** | Distributed / Quantization / Compilation | GPU, kernel, quantization, pruning, latency | CUDA-simulated op or PyTorch quantization stub |

Store the classification at the top of `paper/<paper_id>/notes.md`:
```markdown
# <Paper Title>
- **Type**: CV / Object Detection
- **Paradigm**: CNN backbone + FPN neck + detection head + NMS
- **Core claim to verify**: <1 sentence>
```

## Phase 1 — Paginated Reading

1. Use `skills/pdf_parser.py` to extract text page by page.
2. Read the PDF in order (Abstract → Methods → Experiments).
3. For each page, extract:
   - Algorithmic claims (equations, pseudocode, architecture descriptions)
   - Data flow (input shape → transformation → output shape)
   - Loss functions and training dynamics

## Phase 2 — Logical Mapping

1. Draw a data-flow diagram from input to output in `notes.md`.
2. List every tensor operation described in the paper.
3. Identify which operations are novel (the paper's contribution) vs. standard (BatchNorm, ReLU, etc.).
4. Resolve any ambiguous descriptions — flag in the report if unresolvable.

## Phase 3 — Core Extraction

1. Write a minimal implementation in `paper/<paper_id>/core/`.
2. Use `skills/toy_data_gen.py` to create synthetic inputs.
3. Use `skills/tensor_inspector.py` to verify every tensor shape.
4. Requirements:
   - The code must run end-to-end on synthetic data.
   - All tensor shapes must match the paper's description.
   - No data loading, no checkpointing, no hyperparameter sweeps.
   - ≤ 300 lines per module unless the paper genuinely requires more.

## Phase 4 — LaTeX Review

1. Copy `reports/template.tex` into `paper/<paper_id>/report/review.tex`.
2. Fill in all sections:
   - **Abstract**: One-paragraph summary of the paper and reproduction effort.
   - **Agent's Efforts**: What Claude did — pages read, modules written, challenges.
   - **Logical Mapping**: Detailed data-flow from input to output with tensor shapes.
   - **Core Code**: Link to the extracted implementation.
   - **Bottlenecks**: Missing details, assumptions made, unresolvable ambiguities.
   - **Reproducibility Score**: 1–5 rating with justification.
3. Compile with `pdflatex` if available.

## Quick Reference

| Phase | Tool | Output |
|-------|------|--------|
| 0.1 Registration | manual | `paper/<id>/` workspace |
| 0.2 Classification | manual (skim abstract) | `notes.md` header |
| 1 Paginated Reading | `skills/pdf_parser.py` | page-by-page text |
| 2 Logical Mapping | manual analysis | `notes.md` data-flow diagram |
| 3 Core Extraction | `skills/toy_data_gen.py` + `skills/tensor_inspector.py` | `paper/<id>/core/*.py` |
| 4 LaTeX Review | `reports/template.tex` | `paper/<id>/report/review.tex` |
