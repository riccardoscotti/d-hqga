"""Distributed HQGA, hierarchical model: local HQGA instances coordinated by a higher-level elite selection."""

from __future__ import annotations

from typing import TYPE_CHECKING, Sequence

from dhqga.distributed.base import DistributedStrategy

if TYPE_CHECKING:
    from dhqga.core.backend import QPU
    from dhqga.core.hqga import Result
    from dhqga.core.params import HQGAParams
    from dhqga.problems.base import Problem


class HierarchicalStrategy(DistributedStrategy):
    name = "hierarchical"

    def run(self, problem: Problem, params: HQGAParams, qpus: Sequence[QPU]) -> Result:
        raise NotImplementedError
