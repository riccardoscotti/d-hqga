"""Quantum operators of HQGA.

Each operator acts on the qubits it is given rather than on a whole population
circuit, so the same operator can be used whether a chromosome is on one QPU or
spread over several.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Sequence

if TYPE_CHECKING:
    from qiskit import QuantumCircuit

    from dhqga.core.params import HQGAParams


def initialize(qc: QuantumCircuit, qubits: Sequence[int]) -> None:
    """Put the genes in uniform superposition (first generation)."""
    raise NotImplementedError


def apply_elitism(
    qc: QuantumCircuit,
    elite_qubits: Sequence[int],
    elite_bits: Sequence[int],
    params: HQGAParams,
) -> None:
    """Encode the elite chromosome according to `params.elitism`."""
    raise NotImplementedError


def apply_entanglement(
    qc: QuantumCircuit,
    control_qubits: Sequence[int],
    target_qubits: Sequence[int],
    params: HQGAParams,
) -> None:
    """Entangle a chromosome's genes with the homologous genes of the elite."""
    raise NotImplementedError


def apply_mutation(qc: QuantumCircuit, qubits: Sequence[int], params: HQGAParams) -> None:
    """Mutate each gene independently with probability `params.prob_mut`."""
    raise NotImplementedError
