"""Placement of the logical population onto physical QPUs.

A layout answers one question: where does gene `g` of chromosome `c` live?
The baseline puts everything on a single QPU. The distributed approaches
differ mainly in their layout plus the classical communication they add on top.
For example:

- island:        chromosomes are split into groups, one group per QPU
- gene grouping: gene `g` of every chromosome goes on the same QPU
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class QubitRef:
    qpu: int
    qubit: int


@dataclass
class Layout:
    num_chromosomes: int
    num_genes: int
    placement: dict[tuple[int, int], QubitRef] = field(default_factory=dict)
    """Maps (chromosome, gene) -> physical location."""

    def locate(self, chromosome: int, gene: int) -> QubitRef:
        return self.placement[(chromosome, gene)]

    def qpus(self) -> set[int]:
        return {ref.qpu for ref in self.placement.values()}

    @classmethod
    def single_qpu(cls, num_chromosomes: int, num_genes: int) -> Layout:
        """Baseline layout: all chromosomes on QPU 0, chromosome-major qubit order."""
        raise NotImplementedError
