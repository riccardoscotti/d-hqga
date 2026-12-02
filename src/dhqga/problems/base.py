"""Interface for optimization problems solved by HQGA."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Sequence


class Problem(ABC):
    num_genes: int
    """Length of the binary chromosome."""

    minimize: bool = True

    @abstractmethod
    def evaluate(self, bits: Sequence[int]) -> float:
        """Return the fitness of a classical chromosome."""
