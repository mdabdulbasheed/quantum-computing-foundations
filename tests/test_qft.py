"""Quantum Fourier Transform tests (NumPy, plus Qiskit if installed).

Run:  python -m unittest discover -s tests -v
"""

import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from quantum_foundations import probabilities
from quantum_foundations.qft import (
    apply_inverse_qft,
    apply_qft,
    periodic_state,
    qft_matrix,
)
from quantum_foundations.simulator import zero_state

try:
    import qiskit  # noqa: F401

    HAS_QISKIT = True
except ImportError:
    HAS_QISKIT = False


class TestQFTNumpy(unittest.TestCase):
    def test_qft_matrix_is_unitary(self):
        for n in (1, 2, 3, 4):
            matrix = qft_matrix(n)
            np.testing.assert_allclose(
                matrix @ matrix.conj().T, np.eye(2**n), atol=1e-12
            )

    def test_qft_of_zero_is_uniform_superposition(self):
        probs = probabilities(apply_qft(zero_state(3)))
        np.testing.assert_allclose(probs, [1 / 8] * 8, atol=1e-12)

    def test_periodic_state_peaks_at_multiples_of_n_over_period(self):
        # 4 qubits (N=16), period 4 -> peaks only at 0, 4, 8, 12.
        probs = probabilities(apply_qft(periodic_state(4, 4)))
        expected = np.zeros(16)
        expected[[0, 4, 8, 12]] = 0.25
        np.testing.assert_allclose(probs, expected, atol=1e-12)

    def test_inverse_qft_undoes_qft(self):
        state = periodic_state(4, 4, offset=1)
        np.testing.assert_allclose(
            apply_inverse_qft(apply_qft(state)), state, atol=1e-12
        )


@unittest.skipUnless(HAS_QISKIT, "Qiskit not installed")
class TestQFTQiskit(unittest.TestCase):
    def test_qiskit_qft_matches_numpy_matrix(self):
        from qiskit import QuantumCircuit
        from qiskit.quantum_info import Statevector

        from quantum_foundations.qiskit_circuits import qft_circuit

        # Basis state |001> (numeric value 1) through both QFTs.
        basis = zero_state(3)
        basis[0], basis[1] = 0, 1
        expected = apply_qft(basis)

        circuit = QuantumCircuit(3)
        circuit.x(0)  # qubit 0 is the least significant bit in Qiskit
        circuit.compose(qft_circuit(3), inplace=True)
        actual = Statevector(circuit).data
        np.testing.assert_allclose(actual, expected, atol=1e-12)


if __name__ == "__main__":
    unittest.main()
