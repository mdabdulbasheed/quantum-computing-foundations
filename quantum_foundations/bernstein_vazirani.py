"""Bernstein-Vazirani algorithm: recover a hidden string in ONE query.

Problem: a black box computes f(x) = s . x (mod 2), the parity of the
bits of x where the hidden string s has 1s. Find s.

Classically, each query reveals one bit of information, so n queries
are needed for an n-bit secret (query each basis vector 100...0,
010...0, ...). Bernstein and Vazirani (1993) showed a quantum computer
recovers the whole string with a single oracle query.

The circuit is identical to Deutsch-Jozsa — superposition, oracle with
phase kickback, Hadamards — but the oracle is the linear function
f_s(x) = s . x. The phases (-1)^(s . x) make the final Hadamard layer
interfere constructively at exactly one outcome: x = s itself. So the
measurement result *is* the secret string, with probability 1.
"""

from __future__ import annotations

from .deutsch_jozsa import deutsch_jozsa


def oracle_from_secret(secret: str) -> list[int]:
    """f(x) = s . x (mod 2) for every n-bit x, as a list of 0/1."""
    if not secret or any(bit not in "01" for bit in secret):
        raise ValueError("secret must be a non-empty string of 0s and 1s")
    n = len(secret)
    values = []
    for x in range(2**n):
        bits = format(x, f"0{n}b")
        values.append(sum(int(a) & int(b) for a, b in zip(secret, bits)) % 2)
    return values


def bernstein_vazirani(secret: str) -> dict:
    """Recover the hidden string with one oracle query.

    Returns the recovered string and the full probability table; the
    recovered string has probability (numerically) 1.
    """
    result = deutsch_jozsa(oracle_from_secret(secret))
    probabilities = result["probabilities"]
    recovered = max(probabilities, key=probabilities.get)
    return {"recovered": recovered, "probabilities": probabilities}


def classical_recovery(secret: str) -> tuple[str, int]:
    """The classical strategy: one query per bit. Returns (s, n_queries)."""
    oracle = oracle_from_secret(secret)
    n = len(secret)
    recovered_bits = []
    for position in range(n):
        basis_input = 1 << (n - 1 - position)  # 100...0, 010...0, ...
        recovered_bits.append(str(oracle[basis_input]))
    return "".join(recovered_bits), n
