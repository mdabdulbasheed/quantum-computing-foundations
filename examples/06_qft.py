"""Quantum Fourier Transform: turning periodicity into peaks.

A state that repeats every 4 (on 4 qubits, N = 16) transforms into a
state that can only be measured at multiples of 16/4 = 4. Reading the
peaks reveals the period — the heart of Shor's algorithm.

Run from the repository root:  python examples/06_qft.py
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from quantum_foundations import probabilities
from quantum_foundations.qft import apply_inverse_qft, apply_qft, periodic_state
from quantum_foundations.simulator import zero_state
import numpy as np


def show_peaks(label: str, state) -> None:
    probs = probabilities(state)
    peaks = {format(i, "04b"): round(float(p), 3)
             for i, p in enumerate(probs) if p > 0.001}
    print(f"{label}: {peaks}")


def main() -> None:
    # 1) QFT of a single basis state: uniform magnitudes, phase pattern.
    basis = zero_state(4)
    basis[0] = 0
    basis[1] = 1  # |0001>
    transformed = apply_qft(basis)
    print("QFT|0001> amplitudes (magnitudes all 0.25, phases rotate):")
    print("  ", [f"{a:.2f}" for a in transformed[:8]], "...")

    # 2) Periodic state -> peaks at multiples of N/period.
    print()
    for period in (2, 4, 8):
        state = periodic_state(4, period)
        show_peaks(f"period {period} state -> QFT peaks", apply_qft(state))

    # 3) Inverse QFT undoes the QFT.
    state = periodic_state(4, 4, offset=1)
    restored = apply_inverse_qft(apply_qft(state))
    print("\nInverse QFT restores the original state:",
          bool(np.allclose(restored, state)))


if __name__ == "__main__":
    main()
