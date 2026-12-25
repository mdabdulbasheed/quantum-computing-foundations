"""Tests for the state-vector simulator.

Run from the repository root:  python -m unittest discover -s tests -v
"""

import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from quantum_foundations import (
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
    zero_state,
)
from quantum_foundations.simulator import I


class TestGates(unittest.TestCase):
    def test_gates_are_unitary(self):
        for gate in (I, X, Y, Z, H, S, T):
            np.testing.assert_allclose(gate @ gate.conj().T, I, atol=1e-12)

    def test_x_flips_zero_to_one(self):
        state = apply_single(zero_state(1), X, target=0)
        np.testing.assert_allclose(probabilities(state), [0.0, 1.0])

    def test_hadamard_creates_superposition(self):
        state = apply_single(zero_state(1), H, target=0)
        np.testing.assert_allclose(probabilities(state), [0.5, 0.5])

    def test_hadamard_is_its_own_inverse(self):
        state = apply_single(apply_single(zero_state(1), H, 0), H, 0)
        np.testing.assert_allclose(state, zero_state(1), atol=1e-12)

    def test_state_stays_normalised(self):
        state = zero_state(3)
        for target, gate in enumerate((H, T, S)):
            state = apply_single(state, gate, target)
        self.assertAlmostEqual(float(np.sum(probabilities(state))), 1.0)


class TestTwoQubits(unittest.TestCase):
    def test_cnot_flips_target_only_when_control_is_one(self):
        # |10> -> |11>
        state = zero_state(2)
        state = apply_single(state, X, target=0)
        state = apply_cnot(state, control=0, target=1)
        np.testing.assert_allclose(probabilities(state), [0, 0, 0, 1])

        # |01> -> |01> (control is 0, nothing happens)
        state = apply_single(zero_state(2), X, target=1)
        state = apply_cnot(state, control=0, target=1)
        np.testing.assert_allclose(probabilities(state), [0, 1, 0, 0])

    def test_bell_state_probabilities(self):
        np.testing.assert_allclose(
            probabilities(bell_state()), [0.5, 0.0, 0.0, 0.5]
        )


if __name__ == "__main__":
    unittest.main()
