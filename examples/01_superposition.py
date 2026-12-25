"""Superposition: a Hadamard gate turns |0> into (|0> + |1>) / sqrt(2).

Run from the repository root:  python examples/01_superposition.py
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from quantum_foundations import H, apply_single, probabilities, sample, zero_state


def main() -> None:
    state = apply_single(zero_state(1), H, target=0)
    print("State after Hadamard:", [f"{a:.3f}" for a in state])
    print("Probabilities:       ", [f"{p:.3f}" for p in probabilities(state)])
    print("1024 measurements:   ", sample(state, shots=1024, seed=42))
    print("\nEach measurement gives 0 or 1 with probability 0.5,")
    print("even though the state itself is a single, definite vector.")


if __name__ == "__main__":
    main()
