from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

Bits = tuple[int, ...]


def bits_to_int(bits: Sequence[int]) -> int:
    value = 0
    for bit in bits:
        if bit not in (0, 1):
            raise ValueError(f"not a bit: {bit!r}")
        value = (value << 1) | int(bit)
    return value


def int_to_bits(value: int, num_bits: int) -> Bits:
    if num_bits < 0:
        raise ValueError(f"num_bits must be non-negative, got {num_bits}")
    if not 0 <= value < 2**num_bits:
        raise ValueError(f"{value} does not fit in {num_bits} bits")
    return tuple((value >> shift) & 1 for shift in reversed(range(num_bits)))


def split_bits(bits: Sequence[int], sizes: Sequence[int]) -> list[Bits]:
    if sum(sizes) != len(bits):
        raise ValueError(f"sizes {list(sizes)} do not add up to {len(bits)} bits")
    segments = []
    start = 0
    for size in sizes:
        segments.append(tuple(bits[start : start + size]))
        start += size
    return segments


def _check_interval(lower: float, upper: float) -> None:
    if not lower < upper:
        raise ValueError(f"empty interval [{lower}, {upper}]")


def _check_num_bits(num_bits: int) -> None:
    if num_bits < 1:
        raise ValueError(f"at least one bit is needed, got {num_bits}")


def decode_real(bits: Sequence[int], lower: float, upper: float) -> float:
    _check_num_bits(len(bits))
    _check_interval(lower, upper)
    t = bits_to_int(bits) / (2 ** len(bits) - 1)
    return lower * (1 - t) + upper * t


def encode_real(value: float, num_bits: int, lower: float, upper: float) -> Bits:
    _check_num_bits(num_bits)
    _check_interval(lower, upper)
    if not lower <= value <= upper:
        raise ValueError(f"{value} is outside [{lower}, {upper}]")
    max_index = 2**num_bits - 1
    index = round((value - lower) / (upper - lower) * max_index)
    return int_to_bits(min(index, max_index), num_bits)


@dataclass(frozen=True)
class RealVariable:
    num_bits: int
    lower: float
    upper: float

    def __post_init__(self) -> None:
        _check_num_bits(self.num_bits)
        _check_interval(self.lower, self.upper)

    @property
    def resolution(self) -> float:
        return (self.upper - self.lower) / (2**self.num_bits - 1)

    def decode(self, bits: Sequence[int]) -> float:
        if len(bits) != self.num_bits:
            raise ValueError(f"expected {self.num_bits} bits, got {len(bits)}")
        return decode_real(bits, self.lower, self.upper)

    def encode(self, value: float) -> Bits:
        return encode_real(value, self.num_bits, self.lower, self.upper)


@dataclass(frozen=True)
class RealVectorEncoding:
    variables: tuple[RealVariable, ...]

    @classmethod
    def uniform(cls, num_variables: int, num_bits: int, lower: float, upper: float) -> RealVectorEncoding:
        return cls(tuple(RealVariable(num_bits, lower, upper) for _ in range(num_variables)))

    @property
    def num_bits(self) -> int:
        return sum(variable.num_bits for variable in self.variables)

    def decode(self, bits: Sequence[int]) -> tuple[float, ...]:
        segments = split_bits(bits, [variable.num_bits for variable in self.variables])
        return tuple(variable.decode(segment) for variable, segment in zip(self.variables, segments))

    def encode(self, values: Sequence[float]) -> Bits:
        if len(values) != len(self.variables):
            raise ValueError(f"expected {len(self.variables)} values, got {len(values)}")
        return tuple(bit for variable, value in zip(self.variables, values) for bit in variable.encode(value))
