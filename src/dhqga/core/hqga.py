"""Single-QPU HQGA: the reference implementation the distributed approaches are compared to."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from dhqga.core.backend import QPU
    from dhqga.core.params import HQGAParams
    from dhqga.core.population import Individual
    from dhqga.problems.base import Problem


@dataclass
class Result:
    best: Individual
    history: list[float] = field(default_factory=list)
    """Best fitness per generation."""


def run(problem: Problem, params: HQGAParams, qpu: QPU) -> Result:
    raise NotImplementedError
