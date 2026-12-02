"""HQGA core: building blocks shared by the baseline and every distributed approach.

Nothing in this package should assume a particular distribution strategy. In
particular, do not assume that one chromosome lives entirely on one QPU (the
gene-grouping approach breaks that). Place qubits through `layout.Layout`.
"""

from dhqga.core.params import Elitism, HQGAParams

__all__ = ["Elitism", "HQGAParams"]
