"""Quantum computing foundations: a small state-vector simulator."""

from .simulator import (
    H,
    S,
    T,
    X,
    Y,
    Z,
    apply_cnot,
    apply_single,
    bell_state,
    probabilities,
    sample,
    zero_state,
)

__all__ = [
    "H",
    "S",
    "T",
    "X",
    "Y",
    "Z",
    "apply_cnot",
    "apply_single",
    "bell_state",
    "probabilities",
    "sample",
    "zero_state",
]
