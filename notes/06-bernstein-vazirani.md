# 6. Bernstein–Vazirani: reading a hidden string in one query

## The problem

A black box hides a secret bit-string s of length n. Given any input
x, it answers the parity f(x) = s · x (mod 2): the XOR of the bits of
x where s has 1s. Find s.

Classically, every query returns a single bit of information, and the
secret has n bits — so at least **n queries** are necessary, and n are
enough (query 100...0, 010...0, ... to read s one bit at a time).

Bernstein and Vazirani (1993) recovered the entire string with
**one quantum query**.

## Why one query is enough

The circuit is exactly Deutsch–Jozsa's: Hadamards, one oracle call
with the ancilla in |->, Hadamards again. Phase kickback turns the
oracle's answers into phases (-1)^(s · x) on each input term. The
final Hadamard layer is a Fourier transform over bit-strings, and it
concentrates all amplitude onto the single outcome x = s.

In other words, the secret was encoded in the *pattern of phases*
across all 2^n terms at once, and interference reads that whole
pattern in one measurement. A classical query sees one value of f; a
quantum query, applied to a superposition, touches all values at
once — and the art is arranging for the answer to survive
interference.

## Deutsch–Jozsa vs Bernstein–Vazirani

Same circuit, different promise, different readout:

- Deutsch–Jozsa: f is constant or balanced -> one bit of answer.
- Bernstein–Vazirani: f is linear with secret s -> n bits of answer,
  the string itself.

This was a stepping stone to Simon's algorithm and then Shor's: each
extracts a hidden *structure* (a string, a period) from phase patterns
created by an oracle.

See `examples/05_bernstein_vazirani.py` (NumPy) and
`qiskit_examples/05_bernstein_vazirani_qiskit.py` (Qiskit). Mind the
qubit ordering: Qiskit displays qubit 0 as the rightmost bit, so the
Qiskit circuit maps the secret's leftmost character to the highest
input qubit, keeping the measured bitstring equal to the secret.
