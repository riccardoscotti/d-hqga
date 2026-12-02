"""Classical side of HQGA: measured populations, fitness and elite tracking."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Individual:
    bits: tuple[int, ...]
    fitness: float | None = None


@dataclass
class Population:
    individuals: list[Individual]

    def best(self, minimize: bool = True) -> Individual:
        raise NotImplementedError


def population_from_counts(counts: dict[str, int], num_chromosomes: int, num_genes: int) -> Population:
    """Split a measured bitstring into chromosomes.

    Note that Qiskit orders bitstrings little-endian.
    """
    raise NotImplementedError
