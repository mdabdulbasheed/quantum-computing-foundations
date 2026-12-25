# Roadmap

A study plan towards research-level quantum computing, in milestones.
Each milestone is only marked done when there is runnable code, tests,
and a written note explaining the idea in plain language.

## Milestone 1 — Qubits, gates, entanglement ✅

- [x] Qubit states as unit vectors; measurement probabilities (Born rule)
- [x] Single-qubit gates X, Y, Z, H, S, T as unitary matrices
- [x] Two-qubit states, tensor products, CNOT
- [x] Bell state: creating and verifying entanglement
- [x] First algorithm: Grover search on 2 qubits
- [x] State-vector simulator from scratch (NumPy) with unit tests

## Milestone 2 — Qiskit and standard algorithms

- [x] Re-implement Milestone 1 circuits in Qiskit and compare results
- [x] Deutsch–Jozsa (NumPy + Qiskit, constant vs balanced in one query)
- [x] Bernstein–Vazirani (NumPy + Qiskit, hidden string in one query)
- [x] Quantum Fourier transform (NumPy + Qiskit, periodicity to peaks)
- [ ] Quantum phase estimation
- [ ] Shor's algorithm (small instance, e.g. factoring 15) with a report

## Milestone 3 — Noise, error correction, and research reading

- [ ] Density matrices and simple noise channels
- [ ] Bit-flip / phase-flip codes and the Shor 9-qubit code
- [ ] Read and summarise one quantum computing paper per month

## Milestone 4 — Research-style project

- [ ] Choose a focused question (quantum algorithms / quantum machine
      learning / quantum software)
- [ ] Implement, benchmark against a classical baseline, and write a
      short technical report with reproducible code in this repository
