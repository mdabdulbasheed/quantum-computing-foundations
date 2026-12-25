"""Deutsch-Jozsa: constant vs balanced, in NumPy and (if present) Qiskit.

Run:  python -m unittest discover -s tests -v
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from quantum_foundations.deutsch_jozsa import (
    constant_oracle,
    deutsch_jozsa,
    first_bit_oracle,
    parity_oracle,
)

try:
    import qiskit  # noqa: F401

    HAS_QISKIT = True
except ImportError:
    HAS_QISKIT = False


class TestDeutschJozsaNumpy(unittest.TestCase):
    def test_constant_oracles_give_all_zeros(self):
        for n in (1, 2, 3, 4):
            for value in (0, 1):
                result = deutsch_jozsa(constant_oracle(n, value))
                self.assertEqual(result["verdict"], "constant")
                self.assertAlmostEqual(result["probabilities"]["0" * n], 1.0)

    def test_balanced_oracles_never_give_all_zeros(self):
        for n in (1, 2, 3, 4):
            for oracle in (parity_oracle(n), first_bit_oracle(n)):
                result = deutsch_jozsa(oracle)
                self.assertEqual(result["verdict"], "balanced")
                self.assertAlmostEqual(result["probabilities"]["0" * n], 0.0)

    def test_probabilities_sum_to_one(self):
        result = deutsch_jozsa(parity_oracle(3))
        self.assertAlmostEqual(sum(result["probabilities"].values()), 1.0)


@unittest.skipUnless(HAS_QISKIT, "Qiskit not installed")
class TestDeutschJozsaQiskit(unittest.TestCase):
    def test_qiskit_verdicts_match(self):
        from quantum_foundations.qiskit_circuits import (
            deutsch_jozsa_circuit,
            input_probabilities,
        )

        expected = {
            "constant0": "constant",
            "constant1": "constant",
            "balanced_parity": "balanced",
        }
        for oracle, verdict in expected.items():
            probs = input_probabilities(deutsch_jozsa_circuit(3, oracle), 3)
            got = "constant" if probs.get("000", 0.0) > 0.999 else "balanced"
            self.assertEqual(got, verdict, oracle)


if __name__ == "__main__":
    unittest.main()
