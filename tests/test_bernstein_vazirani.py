"""Bernstein-Vazirani: recover the secret in one query (NumPy + Qiskit).

Run:  python -m unittest discover -s tests -v
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from quantum_foundations.bernstein_vazirani import (
    bernstein_vazirani,
    classical_recovery,
)

try:
    import qiskit  # noqa: F401

    HAS_QISKIT = True
except ImportError:
    HAS_QISKIT = False

SECRETS = ["0", "1", "1011", "01101", "10000001", "11111111", "00000000"]


class TestBernsteinVaziraniNumpy(unittest.TestCase):
    def test_recovers_every_secret_with_certainty(self):
        for secret in SECRETS:
            result = bernstein_vazirani(secret)
            self.assertEqual(result["recovered"], secret)
            self.assertAlmostEqual(result["probabilities"][secret], 1.0)

    def test_classical_needs_one_query_per_bit(self):
        for secret in SECRETS:
            recovered, queries = classical_recovery(secret)
            self.assertEqual(recovered, secret)
            self.assertEqual(queries, len(secret))


@unittest.skipUnless(HAS_QISKIT, "Qiskit not installed")
class TestBernsteinVaziraniQiskit(unittest.TestCase):
    def test_qiskit_recovers_every_secret(self):
        from quantum_foundations.qiskit_circuits import (
            bernstein_vazirani_circuit,
            input_probabilities,
        )

        for secret in SECRETS:
            probs = input_probabilities(
                bernstein_vazirani_circuit(secret), len(secret)
            )
            recovered = max(probs, key=probs.get)
            self.assertEqual(recovered, secret)
            self.assertAlmostEqual(probs[secret], 1.0)


if __name__ == "__main__":
    unittest.main()
