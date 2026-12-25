"""Qiskit circuits must agree with the hand-built NumPy simulator.

Skipped automatically when Qiskit is not installed.
Run:  python -m unittest discover -s tests -v
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

try:
    import qiskit  # noqa: F401

    HAS_QISKIT = True
except ImportError:
    HAS_QISKIT = False


@unittest.skipUnless(HAS_QISKIT, "Qiskit not installed")
class TestQiskitCircuits(unittest.TestCase):
    def test_superposition_probabilities(self):
        from quantum_foundations.qiskit_circuits import (
            probabilities,
            superposition_circuit,
        )

        probs = probabilities(superposition_circuit())
        self.assertAlmostEqual(probs["0"], 0.5)
        self.assertAlmostEqual(probs["1"], 0.5)

    def test_bell_probabilities_match_numpy_simulator(self):
        from quantum_foundations import bell_state
        from quantum_foundations import probabilities as numpy_probabilities
        from quantum_foundations.qiskit_circuits import bell_circuit, probabilities

        qiskit_probs = probabilities(bell_circuit())
        numpy_probs = numpy_probabilities(bell_state())
        for label, expected in zip(["00", "01", "10", "11"], numpy_probs):
            self.assertAlmostEqual(qiskit_probs.get(label, 0.0), float(expected))

    def test_grover_finds_marked_item_with_certainty(self):
        from quantum_foundations.qiskit_circuits import grover_circuit, probabilities

        probs = probabilities(grover_circuit())
        self.assertAlmostEqual(probs["11"], 1.0)
        for label in ("00", "01", "10"):
            self.assertAlmostEqual(probs.get(label, 0.0), 0.0)


if __name__ == "__main__":
    unittest.main()
