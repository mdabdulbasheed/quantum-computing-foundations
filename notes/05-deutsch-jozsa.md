# 5. Deutsch–Jozsa: the first quantum speedup

## The problem (a promise problem)

A black box computes f from n-bit inputs to one output bit. You are
promised f is one of two kinds:

- **Constant** — same output for every input (all 0s, or all 1s).
- **Balanced** — output 0 for exactly half the inputs, 1 for the rest.

Decide which kind it is.

Classically you may be unlucky: seeing the same output again and again
proves nothing until you have checked more than half of all inputs.
Worst case: **2^(n-1) + 1 evaluations** — for n = 30, over 500 million.

Deutsch and Jozsa (1992) showed a quantum computer needs **exactly one
evaluation**, for any n. It was the first proof that quantum computers
can be exponentially faster at an (admittedly artificial) task, and it
introduced the techniques later algorithms build on.

## The trick: phase kickback + interference

1. Put the n input qubits into uniform superposition (Hadamards), and
   one extra ancilla qubit into the state |-> = (|0> - |1>)/sqrt(2).
2. Apply the oracle once: |x>|y> -> |x>|y XOR f(x)>. Because the
   ancilla is |->, flipping it only changes a sign, so each input term
   picks up a phase: |x> -> (-1)^f(x) |x>. The function value has been
   "kicked back" into a phase. This is **phase kickback**.
3. Apply Hadamards to the input qubits again. Now the terms interfere:
   - If f is constant, all phases are equal, and everything reinforces
     into |0...0>.
   - If f is balanced, half the phases are +1 and half are -1, and the
     amplitude of |0...0> cancels to exactly zero.

4. Measure. All zeros -> constant. Anything else -> balanced. Certain,
   every time, after one query.

## Why it matters

Deutsch–Jozsa itself solves no practical problem. Its importance is
the pattern it established — superposition, oracle, phase kickback,
interference — which reappears in Bernstein–Vazirani, Simon's
algorithm, Grover, and ultimately Shor. Understanding *why* the
cancellation in step 3 is exact is understanding quantum algorithms.

See `examples/04_deutsch_jozsa.py` (NumPy) and
`qiskit_examples/04_deutsch_jozsa_qiskit.py` (Qiskit).
