"""Common interface for distributed HQGA approaches.

All approaches share one signature so `experiments/run.py` can benchmark them
side by side on the same problems, parameters and QPU pool.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING, Sequence

if TYPE_CHECKING:
    from dhqga.core.backend import QPU
    from dhqga.core.hqga import Result
    from dhqga.core.params import HQGAParams
    from dhqga.problems.base import Problem


class DistributedStrategy(ABC):
    name: str

    @abstractmethod
    def run(self, problem: Problem, params: HQGAParams, qpus: Sequence[QPU]) -> Result:
        ...
