# Quantum Algorithms Lab

A personal lab notebook for learning and implementing quantum algorithms, by **Ninad Hirani** (Computer Engineering, V.V.P. Engineering College, Rajkot).

It collects my Qiskit, Cirq and PennyLane work: first circuits, a full theory write-up of Shor's algorithm, QUBO optimisation with variational circuits, and solved assignments from the Qnickel quantum computing course (Simon's algorithm, Grover search for Max-Cut, classical gates, and an introduction to Cirq).

## What's inside

| Path | What it covers | Framework |
|---|---|---|
| `notebooks/01-QuantumAlgo.ipynb` | First circuit: Hadamard + measurement on the Aer simulator | Qiskit |
| `notebooks/QuantumAlgo/Shor_Algorithm_Basics.ipynb` | GCD, modular exponentiation and period finding, the classical core of Shor's algorithm | Python / NumPy |
| `notes/Shor-Algorithm.md` | Complete theory notes on Shor's algorithm (QFT, period finding, why it threatens RSA) | Notes |
| `notebooks/quantumoptimization/qubobypennylane.ipynb` | QUBO to Ising Hamiltonian mapping, solved variationally (1-variable, 2-variable and Max-Cut on a triangle graph) | PennyLane |
| `Qnickel/Assign_SimonSolByNH.ipynb` | Simon's algorithm: circuit setup, collecting y values, oracle construction | Qiskit |
| `Qnickel/Assign_GroverMaxCutSolByNH.ipynb` | Grover oracles for a marked state, 2-colouring and Max-Cut | Cirq |
| `Qnickel/Assign_ClassicalGatesSolByNH.ipynb` | Building classical logic gates from quantum gates | Qiskit |
| `Qnickel/Assign_IntroToCirqSolByNH.ipynb` | Introduction to Cirq circuits, moments and simulation | Cirq |
| `notebooks/Python/practice.ipynb` | Python and Qiskit warm-up practice | Python / Qiskit |
| `notebooks/QISKIT_TEMPLATE.ipynb` | Template for starting a new algorithm notebook | Qiskit |

All nine notebooks listed above are historical learning archives: their JSON structure is checked automatically, but the cells have not been re-executed in this verification. The four Qnickel assignments are coursework, not independently developed commercial exercises.

## Getting started

```bash
git clone https://github.com/NinadHirani/quantum-algorithms-lab.git
cd quantum-algorithms-lab

# Conda (recommended)
conda env create -f environment.yml
conda activate quantum-algorithms-lab

# or pip
pip install -r requirements.txt

jupyter notebook
```

See [`QISKIT_SETUP.md`](QISKIT_SETUP.md) for kernel setup, standard imports and troubleshooting.

The two dependency-free examples below are the verified quick start; the historical notebooks are learning material for local simulators. Framework versions and historical notebooks may require environment adjustments; the automated portfolio check validates notebook structure and runs the original measurement and optimization exercises, not the course notebooks. No quantum hardware account is needed.

## Related work

- [CVRP with QAOA](https://github.com/NinadHirani/Solving-the-Capacitated-Vehicle-Routing-Problem-Using-the-Quantum-Approximate-Optimization-Algorithm): research internship project solving the capacitated vehicle routing problem with the Quantum Approximate Optimization Algorithm. Preprint: [Zenodo, DOI 10.5281/zenodo.23394482](https://doi.org/10.5281/zenodo.23394482).

## Author

Ninad Hirani · [GitHub](https://github.com/NinadHirani)

## Original beginner measurement exercise

`python examples/measurement_basics.py H --shots 1000 --seed 42` computes ideal single-qubit Z-basis probabilities and samples them classically with a seeded random number generator. Try `X`, `H H`, and `H Z H` to see interference. There are no external dependencies or quantum hardware calls. Verify with `python -m unittest discover -s tests -v`. The existing notebooks and course-assignment archive are unchanged. This standalone exercise is free educational material, not a commercial course or a hardware benchmark.

## Original weighted Max-Cut optimization exercise

Run `python examples/qubo_basics.py` (Python 3.11+, standard library only).
For a small three-vertex weighted graph, this compares the QUBO energy against the
equivalent Ising energy on all eight possible bitstrings and finds the exact
classical optimum (cut weight 7). This is an exact classical reference, **not** a
quantum advantage, quantum device run, or a reproduction of the historical PennyLane notebook.
The checked-in [optimization result](results/qubo_basics.json) and
[seeded measurement result](results/measurement_basics.json) can be regenerated
using the commands above. Run the six unit tests with
`python -m unittest discover -s tests -v` and verify notebook structure with
`python scripts/check_notebooks.py`. No paid accounts are required.
