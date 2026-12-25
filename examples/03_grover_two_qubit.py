"""Grover search on 2 qubits: find one marked item among four.

Grover's algorithm amplifies the amplitude of the marked item. For
N = 4 items with one marked, a single iteration is exact: the marked
item is measured with probability 1.

Run from the repository root:  python examples/03_grover_two_qubit.py
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from quantum_foundations import H, apply_single, probabilities, sample, zero_state

MARKED = 0b11  # we are searching for the item labelled "11"


def oracle(state: np.ndarray, marked: int) -> np.ndarray:
    """Flip the phase of the marked basis state."""
    result = state.copy()
    result[marked] *= -1
    return result


def diffusion(state: np.ndarray) -> np.ndarray:
    """Reflect amplitudes about their mean:  a_i -> 2*mean(a) - a_i."""
    return 2 * np.mean(state) - state


def main() -> None:
    # Start in uniform superposition over all four items.
    state = zero_state(2)
    state = apply_single(state, H, target=0)
    state = apply_single(state, H, target=1)
    print("Uniform superposition probabilities:",
          [f"{p:.3f}" for p in probabilities(state)])

    # One Grover iteration: oracle + diffusion.
    state = diffusion(oracle(state, MARKED))
    labels = ["00", "01", "10", "11"]
    print("\nAfter one Grover iteration:")
    for label, prob in zip(labels, probabilities(state)):
        print(f"  P({label}) = {prob:.3f}")
    print("\n1024 measurements:", sample(state, shots=1024, seed=42))
    print("\nThe marked item 11 is now certain. Classically, searching")
    print("4 items takes 2.5 guesses on average; Grover used one query.")


if __name__ == "__main__":
    main()
