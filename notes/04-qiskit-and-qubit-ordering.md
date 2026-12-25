# 4. Qiskit, and the qubit-ordering trap

## Why use an SDK at all?

Milestone 1 built circuits from raw matrices. That is the right way to
learn what a gate *is*, but real work uses a quantum SDK such as
[Qiskit](https://www.ibm.com/quantum/qiskit): circuits are built from
named gates, then **transpiled** (rewritten into the native gates and
qubit layout of a specific device), and finally run on a simulator or
real quantum hardware. The physics does not change — the
`qiskit_examples/` folder rebuilds superposition, the Bell state, and
Grover search, and the tests verify the probabilities match the NumPy
simulator exactly.

## Statevector vs shots

`Statevector` gives the exact amplitudes, so probabilities are exact
(0.5, 1.0, ...). Real hardware cannot do that: it runs the circuit
many times (**shots**) and returns counts, from which probabilities
are estimated. The NumPy simulator's `sample()` function mimics shots;
Qiskit's Aer simulator and IBM quantum devices do the same at scale.

## The qubit-ordering trap

Different tools write bitstrings in different orders:

- This repository's NumPy simulator: qubit 0 is the **leftmost** bit.
- Qiskit: qubit 0 is the **rightmost** bit (little-endian).

So a circuit that puts qubit 0 into |1> and leaves qubit 1 in |0> is
reported as `10` by the NumPy simulator and `01` by Qiskit. Neither is
wrong — but mixing conventions silently flips results, and it is one
of the most common beginner bugs in quantum programming. The circuits
in this milestone are symmetric under swapping the qubits, so their
probability tables agree in both conventions; asymmetric circuits
must be compared with the ordering in mind.

## Key takeaway

Learn the matrices first, then let the SDK do the bookkeeping — and
always know which end of the bitstring your qubit 0 lives at.
