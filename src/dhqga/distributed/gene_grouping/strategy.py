"""Distributed HQGA, homologous genes of different chromosomes are placed on the same QPU."""

from __future__ import annotations

from typing import TYPE_CHECKING, Sequence

from dhqga.distributed.base import DistributedStrategy

if TYPE_CHECKING:
    from dhqga.core.backend import QPU
    from dhqga.core.hqga import Result
    from dhqga.core.params import HQGAParams
    from dhqga.problems.base import Problem


class GeneGroupingStrategy(DistributedStrategy):
    name = "gene_grouping"

    def run(self, problem: Problem, params: HQGAParams, qpus: Sequence[QPU]) -> Result:
        raise NotImplementedError
