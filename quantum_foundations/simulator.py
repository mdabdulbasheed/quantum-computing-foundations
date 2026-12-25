"""A tiny state-vector quantum simulator, written from scratch with NumPy.

Conventions
-----------
- A state of ``n`` qubits is a complex vector of length ``2**n``.
- Qubit 0 is the *leftmost* (most significant) qubit in a bitstring, so
  basis index ``0b10`` means qubit 0 is |1> and qubit 1 is |0>.
- Gates are unitary matrices; applying a gate is matrix multiplication.

This is a teaching simulator: it favours clarity over speed and is meant
for a handful of qubits.
"""

from __future__ import annotations

import numpy as np

# ---------------------------------------------------------------------------
# Single-qubit gates
# ---------------------------------------------------------------------------

I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)          # bit flip
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)         # phase flip
H = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)  # Hadamard
S = np.array([[1, 0], [0, 1j]], dtype=complex)
T = np.array([[1, 0], [0, np.exp(1j * np.pi / 4)]], dtype=complex)

# ---------------------------------------------------------------------------
# States
# ---------------------------------------------------------------------------


def zero_state(n_qubits: int) -> np.ndarray:
    """Return the |0...0> state for ``n_qubits`` qubits."""
    state = np.zeros(2**n_qubits, dtype=complex)
    state[0] = 1.0
    return state


def probabilities(state: np.ndarray) -> np.ndarray:
    """Measurement probabilities from the Born rule: p = |amplitude|^2."""
    return np.abs(state) ** 2


def sample(state: np.ndarray, shots: int = 1024, seed: int | None = None) -> dict[str, int]:
    """Sample measurement outcomes, returning {bitstring: count}."""
    n_qubits = int(round(np.log2(len(state))))
    rng = np.random.default_rng(seed)
    outcomes = rng.choice(len(state), size=shots, p=probabilities(state))
    counts: dict[str, int] = {}
    for outcome in outcomes:
        bitstring = format(int(outcome), f"0{n_qubits}b")
        counts[bitstring] = counts.get(bitstring, 0) + 1
    return dict(sorted(counts.items()))


# ---------------------------------------------------------------------------
# Gate application
# ---------------------------------------------------------------------------


def apply_single(state: np.ndarray, gate: np.ndarray, target: int) -> np.ndarray:
    """Apply a single-qubit ``gate`` to qubit ``target``."""
    n_qubits = int(round(np.log2(len(state))))
    if not 0 <= target < n_qubits:
        raise ValueError(f"target {target} out of range for {n_qubits} qubits")
    # Build the full operator as I (x) I (x) gate (x) I ... via kron.
    operator = np.array([[1.0 + 0j]])
    for qubit in range(n_qubits):
        operator = np.kron(operator, gate if qubit == target else I)
    return operator @ state


def apply_cnot(state: np.ndarray, control: int, target: int) -> np.ndarray:
    """Apply CNOT: flip ``target`` when ``control`` is |1>."""
    n_qubits = int(round(np.log2(len(state))))
    if control == target:
        raise ValueError("control and target must differ")
    result = state.copy()
    for index in range(len(state)):
        bits = [(index >> (n_qubits - 1 - q)) & 1 for q in range(n_qubits)]
        if bits[control] == 1:
            flipped = bits.copy()
            flipped[target] ^= 1
            flipped_index = 0
            for bit in flipped:
                flipped_index = (flipped_index << 1) | bit
            result[flipped_index] = state[index]
    return result


def bell_state() -> np.ndarray:
    """Return the Bell state (|00> + |11>) / sqrt(2)."""
    state = zero_state(2)
    state = apply_single(state, H, target=0)
    state = apply_cnot(state, control=0, target=1)
    return state
