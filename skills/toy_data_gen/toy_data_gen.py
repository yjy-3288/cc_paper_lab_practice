"""
Toy data generator — create random tensors for quick validation of
extracted paper logic without real datasets.
"""

from __future__ import annotations

import torch


def random_image_batch(
    batch: int = 4,
    channels: int = 3,
    height: int = 224,
    width: int = 224,
    *,
    seed: int | None = 42,
) -> torch.Tensor:
    """Generate a batch of random images, roughly normalized to [0, 1]."""
    if seed is not None:
        torch.manual_seed(seed)
    return torch.rand(batch, channels, height, width)


def random_text_tokens(
    batch: int = 4,
    seq_len: int = 128,
    vocab_size: int = 30522,
    *,
    seed: int | None = 42,
) -> torch.Tensor:
    """Generate random integer token IDs for NLP tasks."""
    if seed is not None:
        torch.manual_seed(seed)
    return torch.randint(0, vocab_size, (batch, seq_len))


def random_attention_mask(
    batch: int = 4,
    seq_len: int = 128,
    *,
    seed: int | None = 42,
    prob_one: float = 0.9,
) -> torch.Tensor:
    """Generate a random attention mask (1 = attend, 0 = pad)."""
    if seed is not None:
        torch.manual_seed(seed)
    return (torch.rand(batch, seq_len) < prob_one).long()


def random_tabular(
    batch: int = 64,
    num_features: int = 32,
    *,
    seed: int | None = 42,
) -> torch.Tensor:
    """Generate random tabular/vector data."""
    if seed is not None:
        torch.manual_seed(seed)
    return torch.randn(batch, num_features)


def random_graph(
    num_nodes: int = 32,
    num_edges: int = 128,
    node_dim: int = 64,
    *,
    seed: int | None = 42,
) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
    """Generate random graph data: node features, edge index, edge features.

    Returns:
        (node_features, edge_index, edge_features)
    """
    if seed is not None:
        torch.manual_seed(seed)
    node_feat = torch.randn(num_nodes, node_dim)
    edge_index = torch.randint(0, num_nodes, (2, num_edges))
    edge_feat = torch.randn(num_edges, node_dim)
    return node_feat, edge_index, edge_feat


def random_labels(
    batch: int = 4,
    num_classes: int = 10,
    *,
    seed: int | None = 42,
    multilabel: bool = False,
) -> torch.Tensor:
    """Generate random classification labels.

    Args:
        multilabel: If True, returns binary matrix [B, C].
                    If False, returns class indices [B].
    """
    if seed is not None:
        torch.manual_seed(seed)
    if multilabel:
        return (torch.rand(batch, num_classes) > 0.5).float()
    return torch.randint(0, num_classes, (batch,))


def random_audio(
    batch: int = 4,
    channels: int = 1,
    samples: int = 16000,
    *,
    seed: int | None = 42,
) -> torch.Tensor:
    """Generate random audio-like waveforms."""
    if seed is not None:
        torch.manual_seed(seed)
    return torch.randn(batch, channels, samples)


# --- Quick test ---
if __name__ == "__main__":
    print("Image batch:", random_image_batch(2, 3, 32, 32).shape)
    print("Text tokens:", random_text_tokens(2, 16).shape)
    print("Attention mask:", random_attention_mask(2, 16).shape)
    print("Tabular:", random_tabular(2, 8).shape)
    n, ei, ef = random_graph(8, 16, 32)
    print("Graph nodes:", n.shape, "edges:", ei.shape, "edge feats:", ef.shape)
    print("Labels:", random_labels(4, 5).shape)
    print("Audio:", random_audio(2, 1, 8000).shape)
