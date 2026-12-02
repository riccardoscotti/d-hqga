"""Hyperparameters of HQGA."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class Elitism(str, Enum):
    """Elitism variants from the original HQGA paper."""

    REINFORCEMENT = "R"
    DETERMINISTIC = "D"
    QUANTUM = "Q"


@dataclass(frozen=True)
class HQGAParams:
    pop_size: int
    """Number of quantum chromosomes."""

    max_gen: int
    """Number of generations."""

    delta: float
    """Rotation angle used to bias the elite chromosome's genes towards their measured values."""

    prob_mut: float
    """Per-gene mutation probability."""

    prob_dis: float = 0.0
    """Disentanglement probability (used by reinforcement elitism)."""

    elitism: Elitism = Elitism.REINFORCEMENT

    shots: int = 1
    """Measurements per generation. One shot yields one classical population."""

    seed: int | None = None
