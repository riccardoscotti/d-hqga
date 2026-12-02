# d-hqga

A distributed implementation of the Hybrid Quantum Genetic Algorithm (HQGA),
from G. Acampora and A. Vitiello, *Implementing evolutionary optimization on actual
quantum processors*, Information Sciences, 2021.

## Layout

```
src/dhqga/
├── core/            # HQGA building blocks, independent of how work is distributed
│   ├── params.py      # hyperparameters
│   ├── encoding.py    # bitstring <-> problem-space decoding
│   ├── layout.py      # mapping of (chromosome, gene) -> (QPU, qubit)
│   ├── circuit.py     # quantum operators: init, elitism, mutation, entanglement
│   ├── population.py  # classical population from measurements, elite tracking
│   ├── backend.py     # QPU / simulator abstraction
│   └── hqga.py        # single-QPU baseline (the reference algorithm)
├── problems/        # fitness functions and benchmarks
└── distributed/     # one subpackage per distribution approach
    ├── base.py        # common interface all approaches implement
    ├── island/
    ├── hierarchical/
    └── gene_grouping/ # homologous genes of different chromosomes on the same QPU
experiments/         # run scripts and configs for comparing approaches
tests/
```

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest
```
