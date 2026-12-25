# 1. Linear algebra for qubits

## A qubit is a unit vector

A classical bit is 0 or 1. A qubit is a vector in a 2-dimensional
complex space:

    |psi> = alpha|0> + beta|1>,        |alpha|^2 + |beta|^2 = 1

The numbers alpha and beta are **amplitudes**. They are not
probabilities — they can be negative or complex — but measurement
probabilities come from them through the **Born rule**:

    P(0) = |alpha|^2,   P(1) = |beta|^2

The condition |alpha|^2 + |beta|^2 = 1 is just "probabilities sum to 1",
written in vector language: the state vector has length 1.

## Gates are unitary matrices

A quantum gate is a matrix U with U†U = I (unitary). Unitarity is what
keeps the state vector's length — and therefore total probability —
equal to 1. Examples:

- X (bit flip): swaps alpha and beta.
- Z (phase flip): sends beta to -beta. Probabilities do not change,
  but the *relative phase* does, and phase is what later interference
  acts on.
- H (Hadamard): turns |0> into (|0> + |1>)/sqrt(2), an equal
  superposition. Applying H twice returns the original state.

## Many qubits: tensor products

Two qubits live in a 4-dimensional space with basis
|00>, |01>, |10>, |11>. A joint state of separate qubits is a tensor
product, e.g. |0> ⊗ |1> = |01>. In general, n qubits need 2^n
amplitudes — this exponential growth is both the power of quantum
computing and the reason classical simulation becomes impossible
beyond a few dozen qubits.

A gate on one qubit of a larger system is built with Kronecker
products, e.g. H on qubit 0 of two qubits is H ⊗ I. This is exactly
how `apply_single` in the simulator is implemented.

## Key takeaway

Quantum computing is linear algebra with one extra rule: at the end,
you measure, and the Born rule turns amplitudes into probabilities.
Algorithm design is the art of arranging interference so that wrong
answers cancel and right answers reinforce.
