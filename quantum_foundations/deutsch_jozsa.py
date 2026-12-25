"""Deutsch-Jozsa algorithm on the NumPy state-vector simulator.

Problem: a black-box function f takes n-bit inputs and returns one bit.
It is promised to be either CONSTANT (same output for every input) or
BALANCED (output 0 for exactly half the inputs, 1 for the other half).
Decide which, using as few evaluations of f as possible.

Classically, the worst case needs 2^(n-1) + 1 evaluations.
Deutsch-Jozsa needs exactly ONE quantum evaluation (one oracle query),
for any n.

How it works, in one paragraph: put the input register into uniform
superposition and the ancilla qubit into |->. The oracle
|x>|y> -> |x>|y XOR f(x)> then kicks a phase (-1)^f(x) back onto each
input term (phase kickback). A final Hadamard layer makes all terms
interfere: if f is constant they reinforce at |0...0>, and if f is
balanced they cancel there exactly. So measuring all zeros means
"constant"; anything else means "balanced".
"""

from __future__ import annotations

import numpy as np

from .simulator import H, X, apply_single, probabilities, zero_state


def constant_oracle(n_inputs: int, value: int) -> list[int]:
    """f(x) = value for every x. value must be 0 or 1."""
    if value not in (0, 1):
        raise ValueError("constant value must be 0 or 1")
    return [value] * (2**n_inputs)


def parity_oracle(n_inputs: int) -> list[int]:
    """Balanced f: parity (XOR) of all input bits."""
    return [bin(x).count("1") % 2 for x in range(2**n_inputs)]


def first_bit_oracle(n_inputs: int) -> list[int]:
    """Balanced f: the first (leftmost) input bit."""
    return [(x >> (n_inputs - 1)) & 1 for x in range(2**n_inputs)]


def _apply_oracle(state: np.ndarray, oracle_values: list[int], n_inputs: int) -> np.ndarray:
    """|x>|y> -> |x>|y XOR f(x)>. Ancilla is the last (rightmost) qubit."""
    result = state.copy()
    for x, fx in enumerate(oracle_values):
        if fx == 0:
            continue
        index_y0 = (x << 1) | 0
        index_y1 = (x << 1) | 1
        result[index_y0] = state[index_y1]
        result[index_y1] = state[index_y0]
    return result


def deutsch_jozsa(oracle_values: list[int]) -> dict:
    """Run Deutsch-Jozsa for an oracle given as f(x) for x = 0..2^n - 1.

    Returns the input-register measurement probabilities and the verdict:
    "constant" if P(0...0) is (numerically) 1, otherwise "balanced".
    """
    size = len(oracle_values)
    n_inputs = int(round(np.log2(size)))
    if 2**n_inputs != size or n_inputs < 1:
        raise ValueError("oracle_values length must be 2^n for n >= 1")
    if any(v not in (0, 1) for v in oracle_values):
        raise ValueError("oracle values must be 0 or 1")

    ancilla = n_inputs  # last qubit
    state = zero_state(n_inputs + 1)

    # Ancilla into |-> so the oracle produces phase kickback.
    state = apply_single(state, X, target=ancilla)
    state = apply_single(state, H, target=ancilla)
    # Uniform superposition over all inputs.
    for qubit in range(n_inputs):
        state = apply_single(state, H, target=qubit)

    # The single oracle query.
    state = _apply_oracle(state, oracle_values, n_inputs)

    # Interference layer.
    for qubit in range(n_inputs):
        state = apply_single(state, H, target=qubit)

    # Marginal probabilities of the input register (sum over ancilla).
    full = probabilities(state)
    input_probs: dict[str, float] = {}
    for x in range(size):
        label = format(x, f"0{n_inputs}b")
        input_probs[label] = float(full[(x << 1) | 0] + full[(x << 1) | 1])

    zero_label = "0" * n_inputs
    verdict = "constant" if input_probs[zero_label] > 0.999 else "balanced"
    return {"probabilities": input_probs, "verdict": verdict}
