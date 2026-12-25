# Quantum Computing Foundations

A hands-on study repository by **Md Abdul Basheed**, an MCA student at
Aurora's Post Graduate College, Hyderabad, building the mathematical and
programming foundations for research in quantum computing.

The goal of this repository is simple: understand every idea twice — once
as mathematics, and once as code that actually runs. Each topic therefore
comes with a short note, a runnable example, and tests that check the
physics (normalisation, unitarity, and measurement probabilities).

## What is here

| Topic | Note | Example |
|---|---|---|
| Qubits as vectors, gates as matrices | [notes/01-linear-algebra-for-qubits.md](notes/01-linear-algebra-for-qubits.md) | [examples/01_superposition.py](examples/01_superposition.py) |
| Entanglement and the Bell state | [notes/02-entanglement-bell-state.md](notes/02-entanglement-bell-state.md) | [examples/02_bell_state.py](examples/02_bell_state.py) |
| Amplitude amplification (Grover, 2 qubits) | [notes/03-grover-search.md](notes/03-grover-search.md) | [examples/03_grover_two_qubit.py](examples/03_grover_two_qubit.py) |
| The same circuits in Qiskit | [notes/04-qiskit-and-qubit-ordering.md](notes/04-qiskit-and-qubit-ordering.md) | [qiskit_examples/](qiskit_examples/) |
| Deutsch–Jozsa: constant vs balanced in one query | [notes/05-deutsch-jozsa.md](notes/05-deutsch-jozsa.md) | [examples/04_deutsch_jozsa.py](examples/04_deutsch_jozsa.py) |
| Bernstein–Vazirani: hidden string in one query | [notes/06-bernstein-vazirani.md](notes/06-bernstein-vazirani.md) | [examples/05_bernstein_vazirani.py](examples/05_bernstein_vazirani.py) |
| Quantum Fourier Transform: periodicity to peaks | [notes/07-quantum-fourier-transform.md](notes/07-quantum-fourier-transform.md) | [examples/06_qft.py](examples/06_qft.py) |

The core simulator in [`quantum_foundations/simulator.py`](quantum_foundations/simulator.py)
is a small state-vector simulator written from scratch with NumPy — no
quantum SDK required — so every gate can be read as the matrix it is.

## Run it

```bash
pip install -r requirements.txt
python examples/01_superposition.py
python examples/02_bell_state.py
python examples/03_grover_two_qubit.py
python -m unittest discover -s tests -v

# Qiskit versions of the same circuits (optional):
pip install -r requirements-qiskit.txt
python qiskit_examples/02_bell_state_qiskit.py
```

Expected highlights:

- Superposition: a Hadamard on |0⟩ gives P(0) = P(1) = 0.5.
- Bell state: measurement outcomes are only `00` and `11`, each with
  probability 0.5 — the signature of entanglement.
- Grover (2 qubits, one marked item): a single iteration finds the marked
  item with probability 1.0.

## Roadmap

See [ROADMAP.md](ROADMAP.md). Milestone 1 (qubits, gates, entanglement,
first algorithm) is complete, and Milestone 2 has begun with Qiskit
implementations of the same circuits, verified against the NumPy
simulator by tests. Deutsch–Jozsa, Bernstein–Vazirani, and the Quantum
Fourier Transform are done; next are quantum phase estimation, Shor's
algorithm on a small instance, and a first small research-style
project with a written report.

## Licence

MIT — see [LICENSE](LICENSE).
