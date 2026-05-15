"""
Tensor inspector — decorator that logs shape & dtype of every torch.Tensor
passing through a function call. Useful for verifying paper architectures.
"""

from __future__ import annotations

import functools
from typing import Any, Callable

import torch


def inspect_tensors(
    func: Callable[..., Any] | None = None,
    *,
    verbose: bool = True,
    max_depth: int = 3,
    print_fn: Callable[..., None] | None = None,
) -> Callable[..., Any]:
    """Decorator: print shape and dtype of all tensors in args/return value.

    Usage:
        @inspect_tensors
        def forward(x, y):
            return x @ y.T

        @inspect_tensors(verbose=False)
        def loss_fn(pred, target):
            return (pred - target).pow(2).mean()

    Args:
        verbose: If True, also print tensor summaries for nested structures.
        max_depth: Max nesting depth when traversing lists/dicts/tuples.
        print_fn: Custom print function (default: built-in print).
    """
    printer = print_fn or print

    def _describe_tensor(t: torch.Tensor, indent: int = 0) -> str:
        prefix = "  " * indent
        shape_str = "×".join(str(d) for d in t.shape)
        info = f"{prefix}Tensor({shape_str})  dtype={t.dtype}  device={t.device}"
        if t.numel() < 10:
            info += f"  values={t.detach().cpu().tolist()}"
        return info

    def _walk(obj: Any, indent: int = 0) -> None:
        if indent > max_depth:
            printer(f"{'  ' * indent}... (max depth)")
            return
        if isinstance(obj, torch.Tensor):
            printer(_describe_tensor(obj, indent))
        elif isinstance(obj, (list, tuple)):
            for i, item in enumerate(obj):
                printer(f"{'  ' * indent}[{i}]:")
                _walk(item, indent + 1)
        elif isinstance(obj, dict):
            for key, val in obj.items():
                printer(f"{'  ' * indent}{key!r}:")
                _walk(val, indent + 1)

    def decorator(fn: Callable[..., Any]) -> Callable[..., Any]:
        @functools.wraps(fn)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            if verbose:
                printer(f"\n{'='*50}")
                printer(f"Calling: {fn.__name__}")
                printer(f"{'='*50}")
                printer("[Inputs]")
                _walk(args)
                _walk(kwargs)

            result = fn(*args, **kwargs)

            if verbose:
                printer("[Output]")
                _walk(result)
                printer(f"{'='*50}\n")

            return result

        return wrapper

    if func is not None:
        return decorator(func)
    return decorator


# --- Quick test ---
if __name__ == "__main__":
    @inspect_tensors
    def test_fn(x: torch.Tensor, scale: float) -> torch.Tensor:
        return x * scale

    t = torch.randn(2, 3, 4)
    test_fn(t, 0.5)
    test_fn({"a": t.unsqueeze(0)}, scale=2.0)
