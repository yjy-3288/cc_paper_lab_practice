# Paper Reproduction Paradigms by Type

Each paper type has a **minimal reproduction skeleton** — the smallest set of
components that must be implemented to verify the paper's core claim. Use these
as checklists during Phase 2 (Logical Mapping).

---

## CV — Classification / Detection / Segmentation

**Signal keywords:** ImageNet, COCO, mAP, IoU, backbone, FPN, neck, head, NMS

**Skeleton:**
```
Backbone (CNN/ViT)  →  Neck (FPN / identity)  →  Head (classifier / detector)
                                                      │
                                                 Loss (CE / Focal / IoU / L1)
```

**Must extract:**
- [ ] Backbone architecture (or which pretrained backbone + how features are used)
- [ ] Neck: FPN, BiFPN, PAN, or none
- [ ] Head: classification head, bounding box regression, mask head, or keypoint head
- [ ] Post-processing: NMS threshold, top-K selection
- [ ] Loss function: classification + regression + optional auxiliary losses
- [ ] Anchor generation or anchor-free logic (if applicable)

**Skip:**
- Data augmentation pipelines (autoaugment, RandAugment, etc.)
- Learning rate schedules
- Multi-GPU / distributed training boilerplate
- COCO evaluation metric computation

---

## CV — Generation / Restoration

**Signal keywords:** GAN, diffusion, denoising, super-resolution, VAE, generator, discriminator

**Skeleton:**
```
Noise / Degraded Input  →  Generator / UNet  →  Output (image / latent)
                                                   │
                           Discriminator ←──── Input + Output (GAN only)
                                                   │
                                              Loss (L1 / perceptual / adversarial / diffusion)
```

**Must extract:**
- [ ] Generator architecture (UNet, ResNet, ViT decoder, etc.)
- [ ] Noise schedule (diffusion) or degradation model (super-resolution)
- [ ] Training step: forward + loss computation
- [ ] Sampling/inference loop (especially for diffusion models)
- [ ] Discriminator (GAN only)

**Skip:**
- FID/IS/LPIPS evaluation scripts
- Pretrained perceptual loss networks (just stub with random weights)
- Multi-scale or progressive training

---

## NLP — Language Modeling / NLU

**Signal keywords:** transformer, attention, BERT, GPT, perplexity, GLUE, MLM, CLM

**Skeleton:**
```
Token IDs [B, L]  →  Embedding  →  Transformer Blocks (×N)
                      │                │
                  Positional        Self-Attention + FFN
                                     │
                                  Output Head (LM / classifier)  →  Loss
```

**Must extract:**
- [ ] Token + positional embedding
- [ ] Attention mechanism (self, causal, cross, sparse, etc.)
- [ ] Transformer block (attention + FFN + norms)
- [ ] Output head (LM head, classification head, etc.)
- [ ] Loss function (cross-entropy, contrastive, etc.)
- [ ] Any novel attention variant or positional encoding

**Skip:**
- Tokenizer training / SentencePiece / BPE
- Data preprocessing and masking logic
- GLUE/SuperGLUE evaluation pipelines
- Gradient accumulation / mixed precision

---

## NLP — Sequence Generation / Machine Translation

**Signal keywords:** BLEU, beam search, encoder-decoder, cross-attention, autoregressive

**Skeleton:**
```
Source Tokens [B, L_s]  →  Encoder  →  Hidden States [B, L_s, D]
                                            │
Target Tokens [B, L_t]  →  Decoder  ←──────┘ (cross-attention)
                                │
                            Output Head  →  Logits [B, L_t, V]
```

**Must extract:**
- [ ] Encoder stack
- [ ] Decoder stack (with cross-attention to encoder output)
- [ ] Autoregressive generation loop (or teacher forcing for training)
- [ ] Beam search or sampling logic (if novel)

**Skip:**
- BLEU/ROUGE/METEOR computation
- Subword tokenization
- Data loading and batching

---

## Multimodal — Vision-Language

**Signal keywords:** CLIP, contrastive, image-text, alignment, vision encoder, text encoder

**Skeleton:**
```
Image  →  Vision Encoder  →  Image Embedding [B, D]
                                              │
Text   →  Text Encoder   →  Text Embedding [B, D]
                                              │
                            Contrastive Loss / Cross-Attention Fusion
```

**Must extract:**
- [ ] Vision encoder (ViT, ResNet, etc.) — or which pretrained model
- [ ] Text encoder (transformer, BERT, etc.) — or which pretrained model
- [ ] Projection layer(s) (if dual encoder maps to shared space)
- [ ] Contrastive loss (InfoNCE, symmetric CE, etc.)
- [ ] Fusion module (cross-attention, concatenation, gating — if applicable)

**Skip:**
- Large-scale data loading (LAION, CC12M, etc.)
- Image preprocessing / text tokenization pipelines
- Zero-shot evaluation protocols

---

## Multimodal — Audio-Visual / Video

**Signal keywords:** temporal, fusion, multi-stream, audiovisual, video transformer

**Skeleton:**
```
Video Frames [B, T, C, H, W]  →  Visual Encoder  →  Visual Features [B, T', D_v]
                                                                         │
Audio Waveform [B, T_a]       →  Audio Encoder   →  Audio Features [B, T', D_a]
                                                                         │
                                          Fusion Module ────────────────┘
```

**Must extract:**
- [ ] Visual encoder (2D CNN + temporal pooling, 3D CNN, or ViT)
- [ ] Audio encoder (spectrogram + CNN, wav2vec-style, etc.)
- [ ] Temporal alignment / synchronization logic
- [ ] Fusion module (concatenation, cross-attention, gating)

**Skip:**
- Video decoding / frame extraction
- Audio preprocessing / feature extraction
- Multi-GPU distributed evaluation

---

## Speech / Audio

**Signal keywords:** spectrogram, mel, waveform, WER, MOS, ASR, TTS

**Skeleton:**
```
Waveform [B, T]  →  Feature Extractor (mel / conv)  →  Encoder
                                                            │
                                          Decoder / Classifier  →  Output
```

**Must extract:**
- [ ] Feature extraction (mel spectrogram, conv subsampling, etc.)
- [ ] Encoder (CNN, transformer, conformer, etc.)
- [ ] Decoder (transformer, CTC head, transducer, etc.)
- [ ] Loss (CTC, RNN-T, cross-entropy, etc.)

**Skip:**
- WER/CER/MOS computation
- Audio file loading and preprocessing
- Language model integration for ASR

---

## RL / Decision

**Signal keywords:** reward, state, action, policy gradient, DQN, MARL, PPO

**Skeleton:**
```
State [B, D_s]  →  Policy Network  →  Action Distribution [B, D_a]
                                          │
                                     Value Network  →  Scalar [B, 1]
                                          │
                                     Loss (policy + value + entropy)
```

**Must extract:**
- [ ] Policy network architecture
- [ ] Value network architecture (if actor-critic)
- [ ] Loss computation (policy gradient, TD error, etc.)
- [ ] Advantage estimation (if applicable — GAE, etc.)
- [ ] Replay buffer logic (if DQN-style) — simplified version

**Skip:**
- Environment interaction loop (use synthetic states/actions)
- Atari/OpenAI Gym wrappers
- Distributed rollout collection
- Hyperparameter tuning

---

## Graph / Geometric

**Signal keywords:** adjacency, message passing, node/edge, GCN, PointNet, GNN

**Skeleton:**
```
Node Features [N, D_n]  →  Message Passing  →  Updated Nodes [N, D']
Edge Features [E, D_e]  →      Layers       →  Updated Edges [E, D'']
                                           │
                                      Readout / Pooling  →  Graph-level Output
```

**Must extract:**
- [ ] Message function (how node/edge features interact)
- [ ] Aggregation function (sum, mean, max, attention)
- [ ] Update function (how features are transformed after aggregation)
- [ ] Readout / global pooling (if graph-level task)

**Skip:**
- Graph construction from raw data
- Batch graph loading
- Large-scale graph datasets (OGB, etc.)

---

## Theory / Optimization

**Signal keywords:** theorem, lemma, convergence rate, regret, bound

**Skeleton:**
```
Pseudocode  →  NumPy implementation of the core update rule
                      │
                 Verify the algorithm runs on synthetic data
                 (no need to match convergence rates — just check correctness)
```

**Must extract:**
- [ ] The update rule / algorithm as pseudocode → numpy
- [ ] Any novel step-size / momentum / variance reduction mechanism
- [ ] Minimal test case that exercises the algorithm

**Skip:**
- Full convergence experiments
- Comparison with baselines
- Real dataset benchmarks

---

## Systems / HPC

**Signal keywords:** GPU, kernel, quantization, pruning, latency, throughput

**Skeleton:**
```
Original Op  →  Optimized Op (simulated)  →  Comparison of output values
                   │
              (CUDA-simulated via PyTorch or torch.quantization)
```

**Must extract:**
- [ ] The novel operator (quantization scheme, pruning mask, kernel logic)
- [ ] Reference implementation against which correctness is compared
- [ ] Minimal unit test proving the outputs match within tolerance

**Skip:**
- Actual CUDA kernel compilation
- Latency/throughput benchmarks
- Hardware-specific profiling
