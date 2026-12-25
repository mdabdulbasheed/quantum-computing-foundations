# 3. Grover search and amplitude amplification

## The problem

Given an unstructured list of N items with one marked item, find it.
Classically there is no shortcut: on average N/2 checks are needed.
Grover's algorithm (1996) needs only about (pi/4)sqrt(N) checks — a
quadratic speedup, and provably the best possible for this problem.

## The idea: rotate towards the answer

Start in the uniform superposition over all N items. Each Grover
iteration does two things:

1. **Oracle** — flip the phase (sign) of the marked item's amplitude.
   Probabilities do not change yet; only the sign does.
2. **Diffusion** — reflect every amplitude about the mean amplitude.
   The marked item, whose amplitude is now below the mean, is pushed
   up; all others are pushed down.

Geometrically, each iteration rotates the state vector by a fixed
angle towards the marked item. After roughly (pi/4)sqrt(N) rotations
the state points almost exactly at the answer, and measurement
succeeds with high probability. Rotating too far overshoots — knowing
when to stop is part of the algorithm.

## The 2-qubit case

For N = 4, the rotation angle makes a single iteration exact: the
marked item's probability becomes 1. `examples/03_grover_two_qubit.py`
shows this numerically, with the diffusion step implemented directly
as "reflect about the mean".

## Key takeaway

Grover is interference used as a search strategy: mark the answer
with a phase, then let interference amplify it. The same
amplitude-amplification idea appears inside many larger quantum
algorithms.
