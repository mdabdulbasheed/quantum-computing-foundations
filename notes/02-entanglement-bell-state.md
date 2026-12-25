# 2. Entanglement and the Bell state

## Creating a Bell state

Start from |00>, apply Hadamard to the first qubit, then CNOT
(control = first qubit, target = second):

    |00> --H--> (|00> + |10>)/sqrt(2) --CNOT--> (|00> + |11>)/sqrt(2)

The final state is the **Bell state** |Phi+>. Measuring gives 00 with
probability 1/2 and 11 with probability 1/2; 01 and 10 never occur.
See `examples/02_bell_state.py`.

## Why this is entanglement

The Bell state cannot be written as a product of one state for each
qubit. If it could, say (a|0> + b|1>) ⊗ (c|0> + d|1>), expanding gives
amplitudes ac, ad, bc, bd for 00, 01, 10, 11. Matching the Bell state
needs ad = bc = 0 but ac and bd nonzero — impossible. So the pair has
a definite joint state while neither qubit has a state of its own.
That is **entanglement**.

Each qubit measured alone looks perfectly random (50/50), yet the two
outcomes always agree. The information lives in the correlation, not
in either qubit separately.

## Why it matters

Entanglement is a resource: it powers quantum teleportation,
superdense coding, device-independent cryptography, and the speedups
of algorithms such as Shor's. It is also fragile — interaction with
the environment destroys it (decoherence), which is the central
engineering challenge of quantum hardware and the reason quantum
error correction exists.
