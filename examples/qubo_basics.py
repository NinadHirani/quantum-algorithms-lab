"""Small exact QUBO/Ising equivalence exercise; no quantum hardware or dependencies."""
from itertools import product
from fractions import Fraction
import json

# Minimize negative Max-Cut on an original weighted three-vertex graph.
# QUBO: -sum(w * (x_i + x_j - 2*x_i*x_j)).
EDGES = ((0, 1, 2), (1, 2, 3), (0, 2, 4))


def qubo(bits):
    return -sum(w * (bits[i] + bits[j] - 2 * bits[i] * bits[j]) for i, j, w in EDGES)


def ising(bits):
    spins = tuple(1 - 2 * b for b in bits)
    return sum(Fraction(w, 2) * (spins[i] * spins[j] - 1) for i, j, w in EDGES)


def solve():
    states = []
    for bits in product((0, 1), repeat=3):
        energy = qubo(bits)
        assert energy == ising(bits)
        states.append({"bits": "".join(map(str, bits)), "energy": energy})
    optimum = min(state["energy"] for state in states)
    return {"method": "exhaustive classical enumeration", "states": states,
            "minimum_energy": optimum, "maximum_cut_weight": -optimum,
            "optimal_bitstrings": [s["bits"] for s in states if s["energy"] == optimum]}


if __name__ == "__main__":
    print(json.dumps(solve(), indent=2))
