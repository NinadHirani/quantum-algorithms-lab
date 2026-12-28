"""A local, dependency-free introduction to single-qubit measurement.

The amplitudes are computed analytically for I, X, H and Z. Sampling is classical
and seeded for reproducibility; this does not run on a quantum device.
"""
from __future__ import annotations
from math import sqrt
from random import Random
import argparse
import json

GATES = {"I": ((1, 0), (0, 1)), "X": ((0, 1), (1, 0)),
         "H": ((1/sqrt(2), 1/sqrt(2)), (1/sqrt(2), -1/sqrt(2))), "Z": ((1, 0), (0, -1))}


def probabilities(gates):
    a, b = 1.0, 0.0
    for gate in gates:
        if gate not in GATES:
            raise ValueError(f"Unknown gate: {gate}")
        (m00, m01), (m10, m11) = GATES[gate]
        a, b = m00*a+m01*b, m10*a+m11*b
    norm = a*a+b*b
    return {"0": a*a/norm, "1": b*b/norm}


def sample(gates, shots=1000, seed=42):
    if type(shots) is not int or not 1 <= shots <= 100_000:
        raise ValueError("Shots must be an integer from 1 to 100000")
    p = probabilities(gates)
    rng = Random(seed)
    zero = sum(rng.random() < p["0"] for _ in range(shots))
    return {"probabilities": p, "counts": {"0": zero, "1": shots-zero}, "shots": shots,
            "method": "classical seeded sampling of analytical single-qubit amplitudes"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("gates", nargs="*", metavar="GATE", help="I, X, H or Z (default: H)")
    parser.add_argument("--shots", type=int, default=1000)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    try:
        print(json.dumps(sample(args.gates or ["H"], args.shots, args.seed), indent=2))
    except ValueError as exc:
        parser.error(str(exc))
