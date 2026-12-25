"""The Milestone 1 circuits, re-implemented with Qiskit.

Milestone 1 built these circuits by hand with NumPy matrices. Here the
same circuits are built with Qiskit's QuantumCircuit, and the exact
measurement probabilities are read from the statevector. The tests in
tests/test_qiskit_circuits.py check that both implementations agree.

Qubit-ordering note: Qiskit labels qubits little-endian (qubit 0 is the
rightmost bit in a displayed bitstring), while the NumPy simulator in
simulator.py treats qubit 0 as the leftmost bit. The circuits here are
symmetric under swapping the two qubits, so their probability tables
match either way — see notes/04-qiskit-and-qubit-ordering.md.
"""

from __future__ import annotations

from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector


def superposition_circuit() -> QuantumCircuit:
    """Hadamard on one qubit: |0> -> (|0> + |1>) / sqrt(2)."""
    circuit = QuantumCircuit(1)
    circuit.h(0)
    return circuit


def bell_circuit() -> QuantumCircuit:
    """Hadamard + CNOT: |00> -> (|00> + |11>) / sqrt(2)."""
    circuit = QuantumCircuit(2)
    circuit.h(0)
    circuit.cx(0, 1)
    return circuit


def grover_circuit() -> QuantumCircuit:
    """One Grover iteration on 2 qubits, marking the item |11>.

    Oracle: a controlled-Z flips the phase of |11> only.
    Diffusion: H, X, controlled-Z, X, H on both qubits reflects the
    amplitudes about their mean. For 4 items and one marked item this
    single iteration is exact.
    """
    circuit = QuantumCircuit(2)
    # Uniform superposition over all four items.
    circuit.h([0, 1])
    # Oracle: mark |11> with a phase flip.
    circuit.cz(0, 1)
    # Diffusion operator.
    circuit.h([0, 1])
    circuit.x([0, 1])
    circuit.cz(0, 1)
    circuit.x([0, 1])
    circuit.h([0, 1])
    return circuit


def probabilities(circuit: QuantumCircuit) -> dict[str, float]:
    """Exact measurement probabilities, as {bitstring: probability}."""
    state = Statevector.from_instruction(circuit)
    return {
        str(bitstring): float(probability)
        for bitstring, probability in sorted(state.probabilities_dict().items())
    }
