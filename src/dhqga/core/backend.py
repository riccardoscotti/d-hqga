"""Abstraction over the QPUs (real or simulated) that circuits run on."""

from __future__ import annotations

from typing import TYPE_CHECKING, Protocol

if TYPE_CHECKING:
    from qiskit import QuantumCircuit


class QPU(Protocol):
    name: str
    num_qubits: int

    def run(self, circuit: QuantumCircuit, shots: int) -> dict[str, int]:
        """Execute `circuit` and return measurement counts."""
        ...


class AerQPU:
    """Local simulator with an artificial qubit limit, to emulate small devices."""

    def __init__(self, name: str, num_qubits: int, seed: int | None = None) -> None:
        self.name = name
        self.num_qubits = num_qubits
        self.seed = seed

    def run(self, circuit: QuantumCircuit, shots: int) -> dict[str, int]:
        raise NotImplementedError
