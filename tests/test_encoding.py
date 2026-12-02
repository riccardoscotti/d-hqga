import itertools

import pytest

from dhqga.core.encoding import (
    RealVariable,
    RealVectorEncoding,
    bits_to_int,
    decode_real,
    encode_real,
    int_to_bits,
    split_bits,
)


def test_bits_are_most_significant_first():
    assert bits_to_int((1, 0, 0)) == 4
    assert bits_to_int((0, 0, 1)) == 1
    assert int_to_bits(4, 3) == (1, 0, 0)


def test_int_bits_round_trip():
    for value in range(16):
        assert bits_to_int(int_to_bits(value, 4)) == value


def test_empty_bits_is_zero():
    assert bits_to_int(()) == 0
    assert int_to_bits(0, 0) == ()


@pytest.mark.parametrize("bits", [(0, 2), (1, -1), ("1",)])
def test_bits_to_int_rejects_non_bits(bits):
    with pytest.raises(ValueError):
        bits_to_int(bits)


@pytest.mark.parametrize("value, num_bits", [(-1, 3), (8, 3), (1, 0)])
def test_int_to_bits_rejects_values_that_do_not_fit(value, num_bits):
    with pytest.raises(ValueError):
        int_to_bits(value, num_bits)


def test_decode_hits_both_endpoints_exactly():
    assert decode_real((0, 0, 0), -5.12, 5.12) == -5.12
    assert decode_real((1, 1, 1), -5.12, 5.12) == 5.12


def test_decode_is_uniform_grid():
    points = [decode_real(bits, 0.0, 7.0) for bits in itertools.product((0, 1), repeat=3)]
    assert points == pytest.approx([0, 1, 2, 3, 4, 5, 6, 7])


def test_encode_decode_round_trip_on_grid_points():
    for bits in itertools.product((0, 1), repeat=5):
        assert encode_real(decode_real(bits, -2.0, 3.0), 5, -2.0, 3.0) == bits


def test_encode_picks_nearest_grid_point():
    assert encode_real(2.4, 3, 0.0, 7.0) == int_to_bits(2, 3)
    assert encode_real(2.6, 3, 0.0, 7.0) == int_to_bits(3, 3)


@pytest.mark.parametrize("lower, upper", [(1.0, 1.0), (2.0, 1.0)])
def test_empty_interval_is_rejected(lower, upper):
    with pytest.raises(ValueError):
        decode_real((0, 1), lower, upper)
    with pytest.raises(ValueError):
        RealVariable(2, lower, upper)


def test_zero_bits_is_rejected():
    with pytest.raises(ValueError):
        decode_real((), 0.0, 1.0)
    with pytest.raises(ValueError):
        RealVariable(0, 0.0, 1.0)


def test_encode_rejects_out_of_range_value():
    with pytest.raises(ValueError):
        encode_real(1.5, 3, 0.0, 1.0)


def test_split_bits():
    assert split_bits((1, 0, 1, 1, 0), (2, 3)) == [(1, 0), (1, 1, 0)]
    with pytest.raises(ValueError):
        split_bits((1, 0, 1), (2, 2))


def test_variable_resolution():
    assert RealVariable(3, 0.0, 7.0).resolution == 1.0


def test_variable_rejects_wrong_length():
    with pytest.raises(ValueError):
        RealVariable(3, 0.0, 1.0).decode((0, 1))


def test_vector_encoding_round_trip():
    encoding = RealVectorEncoding((RealVariable(2, 0.0, 3.0), RealVariable(3, -7.0, 0.0)))
    assert encoding.num_bits == 5
    assert encoding.decode((1, 0, 0, 1, 1)) == pytest.approx((2.0, -4.0))
    assert encoding.encode((2.0, -4.0)) == (1, 0, 0, 1, 1)


def test_uniform_vector_encoding():
    encoding = RealVectorEncoding.uniform(num_variables=2, num_bits=4, lower=-1.0, upper=1.0)
    assert encoding.num_bits == 8
    assert encoding.decode((0,) * 4 + (1,) * 4) == (-1.0, 1.0)


def test_vector_encoding_rejects_wrong_number_of_values():
    encoding = RealVectorEncoding.uniform(2, 3, 0.0, 1.0)
    with pytest.raises(ValueError):
        encoding.encode((0.5,))
