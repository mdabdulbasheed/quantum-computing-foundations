"""Quantum Fourier Transform (QFT) on the NumPy simulator.

The QFT is the quantum analogue of the discrete Fourier transform. On
n qubits (N = 2^n basis states) it maps

    |x>  ->  (1/sqrt(N)) * sum_y exp(2*pi*i*x*y/N) |y>

That is, every output amplitude has the same magnitude 1/sqrt(N), and
all the information about x sits in the *phases*. A periodic input
state becomes a state whose measurement probabilities peak at
multiples of N / period — which is how Shor's algorithm reads out a
period, and how quantum phase estimation reads out an eigenvalue.

As a circuit, the QFT needs only O(n^2) gates (Hadamards and
controlled phase rotations, plus swaps), versus O(N log N) operations
for the classical FFT on N amplitudes. The catch: the output is a
quantum state, so you cannot read all N amplitudes — you can only
sample from them. The QFT is useful when a *property* of the
transformed state (a period, a phase) is what you want.
"""

from __future__ import annotations

import numpy as np


def qft_matrix(n_qubits: int) -> np.ndarray:
    """The N x N QFT matrix, F[y, x] = exp(2*pi*i*x*y/N) / sqrt(N)."""
    n = 2**n_qubits
    x = np.arange(n)
    return np.exp(2j * np.pi * np.outer(x, x) / n) / np.sqrt(n)


def apply_qft(state: np.ndarray) -> np.ndarray:
    """Apply the QFT to a state vector."""
    n_qubits = int(round(np.log2(len(state))))
    return qft_matrix(n_qubits) @ state


def apply_inverse_qft(state: np.ndarray) -> np.ndarray:
    """Apply the inverse QFT (the conjugate transpose of the QFT)."""
    n_qubits = int(round(np.log2(len(state))))
    return qft_matrix(n_qubits).conj().T @ state


def periodic_state(n_qubits: int, period: int, offset: int = 0) -> np.ndarray:
    """Uniform superposition of |offset>, |offset+period>, ... (< 2^n).

    This is the kind of state period-finding produces. Its QFT peaks
    at multiples of N/period when the period divides N.
    """
    n = 2**n_qubits
    indices = list(range(offset, n, period))
    state = np.zeros(n, dtype=complex)
    state[indices] = 1.0 / np.sqrt(len(indices))
    return state
