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
from qiskit.circuit.library import QFTGate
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


def deutsch_jozsa_circuit(n_inputs: int, oracle: str) -> QuantumCircuit:
    """Deutsch-Jozsa circuit for a named oracle.

    oracle is one of:
      "constant0"       f(x) = 0
      "constant1"       f(x) = 1
      "balanced_parity" f(x) = parity (XOR) of all input bits

    The ancilla is the last qubit (index n_inputs). Measure the input
    qubits: all zeros means constant, anything else means balanced.
    """
    if oracle not in ("constant0", "constant1", "balanced_parity"):
        raise ValueError(f"unknown oracle: {oracle}")
    ancilla = n_inputs
    circuit = QuantumCircuit(n_inputs + 1)
    # Ancilla into |-> for phase kickback; inputs into superposition.
    circuit.x(ancilla)
    circuit.h(ancilla)
    circuit.h(range(n_inputs))
    # The single oracle query.
    if oracle == "constant1":
        circuit.x(ancilla)
    elif oracle == "balanced_parity":
        for qubit in range(n_inputs):
            circuit.cx(qubit, ancilla)
    # Interference layer.
    circuit.h(range(n_inputs))
    return circuit


def bernstein_vazirani_circuit(secret: str) -> QuantumCircuit:
    """Bernstein-Vazirani circuit recovering the hidden string `secret`.

    Oracle: CNOT from each input qubit where the secret has a 1 into
    the ancilla, computing f(x) = s . x (mod 2). Qiskit displays qubit
    0 as the rightmost bit, so the secret's leftmost character maps to
    the highest input qubit; the measured input bitstring then equals
    the secret exactly. Ancilla is qubit len(secret).
    """
    if not secret or any(bit not in "01" for bit in secret):
        raise ValueError("secret must be a non-empty string of 0s and 1s")
    n_inputs = len(secret)
    ancilla = n_inputs
    circuit = QuantumCircuit(n_inputs + 1)
    circuit.x(ancilla)
    circuit.h(ancilla)
    circuit.h(range(n_inputs))
    for position, bit in enumerate(secret):
        if bit == "1":
            circuit.cx(n_inputs - 1 - position, ancilla)
    circuit.h(range(n_inputs))
    return circuit


def qft_circuit(n_qubits: int, inverse: bool = False) -> QuantumCircuit:
    """Quantum Fourier Transform circuit (Qiskit's QFTGate).

    Decomposed, this is Hadamards + controlled phase rotations + swaps.
    Its statevector matches the NumPy qft_matrix in qft.py exactly,
    which the tests verify.
    """
    circuit = QuantumCircuit(n_qubits)
    gate = QFTGate(n_qubits)
    circuit.append(gate.inverse() if inverse else gate, range(n_qubits))
    return circuit


def input_probabilities(circuit: QuantumCircuit, n_inputs: int) -> dict[str, float]:
    """Probabilities of the input register, summed over the ancilla.

    Qiskit bitstrings are little-endian (qubit 0 rightmost) and the
    ancilla is the highest qubit, so it is the leftmost character.
    """
    result: dict[str, float] = {}
    for bitstring, probability in probabilities(circuit).items():
        label = bitstring[1:]  # drop the ancilla bit
        result[label] = result.get(label, 0.0) + probability
    return dict(sorted(result.items()))


def probabilities(circuit: QuantumCircuit) -> dict[str, float]:
    """Exact measurement probabilities, as {bitstring: probability}."""
    state = Statevector.from_instruction(circuit)
    return {
        str(bitstring): float(probability)
        for bitstring, probability in sorted(state.probabilities_dict().items())
    }
