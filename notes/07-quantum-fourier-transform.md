# 7. Quantum Fourier Transform

## What it is

The classical Fourier transform turns a signal into its frequencies:
a repeating pattern becomes a few sharp peaks. The **Quantum Fourier
Transform (QFT)** does the same to a quantum state. On n qubits
(N = 2^n):

    |x>  ->  (1/sqrt(N)) * sum_y exp(2*pi*i*x*y/N) |y>

Every output amplitude has equal magnitude; x is encoded entirely in
the phases. Feed in a *periodic* superposition — say, on 4 qubits,
(|0> + |4> + |8> + |12>)/2, repeating every 4 — and the output can
only be measured at multiples of N/period = 4: outcomes 0, 4, 8, 12,
each with probability 1/4. The period, hidden in the input pattern,
becomes visible as peaks. See `examples/06_qft.py`.

## Why it is fast, and the catch

As a circuit the QFT needs O(n^2) gates: Hadamards, controlled phase
rotations by angles pi/2, pi/4, pi/8, ..., and a final layer of swaps
to fix qubit order. The classical FFT on N = 2^n amplitudes needs
O(N log N) operations — exponentially more.

The catch is readout. The QFT output is a quantum state; measuring it
gives one sample, not the list of amplitudes. So the QFT does not
speed up ordinary signal processing. It is powerful when the answer
you want is a *global property* that interference concentrates into a
few measurable peaks:

- **Period finding** -> Shor's factoring algorithm.
- **Quantum phase estimation** -> eigenvalues of a unitary, used in
  quantum chemistry and beyond.

## Connection to what came before

Deutsch–Jozsa and Bernstein–Vazirani already used a 1-bit Fourier
transform: the final Hadamard layer is the QFT over bit-strings
(Hadamard = QFT on one qubit, up to convention). The general QFT is
the same idea with finer phase rotations, reading out periods and
phases instead of just signs.

See `examples/06_qft.py` (NumPy) and
`qiskit_examples/06_qft_qiskit.py` (Qiskit, using QFTGate; the tests
check the two agree amplitude-for-amplitude).
