
import pytest

from lfsr import generate_lfsr
from berlekamp_massey import berlekamp_massey
from prediction import predict_bits


# -----------------------------------------
# Tests de validation du LFSR
# -----------------------------------------

def test_empty_seed():
    with pytest.raises(ValueError):
        generate_lfsr([], [1], 10)


def test_all_zero_seed():
    with pytest.raises(ValueError):
        generate_lfsr([0, 0, 0], [1, 3], 10)


def test_invalid_seed():
    with pytest.raises(ValueError):
        generate_lfsr([1, 2, 0], [1], 10)


def test_invalid_taps():
    with pytest.raises(ValueError):
        generate_lfsr([1, 0, 1], [4], 10)


def test_invalid_length():
    with pytest.raises(ValueError):
        generate_lfsr([1, 0, 1], [1, 3], 2)


# -----------------------------------------
# Tests de validation Berlekamp-Massey
# -----------------------------------------

def test_empty_sequence():
    L, polynomial = berlekamp_massey([])

    assert L == 0
    assert polynomial == [1]


def test_invalid_sequence():
    with pytest.raises(ValueError):
        berlekamp_massey([1, 0, 2, 1])


def test_valid_sequence():
    sequence = [1, 0, 1, 0, 0, 1, 1, 1, 0, 1]

    L, polynomial = berlekamp_massey(sequence)

    assert L == 3
    assert polynomial == [1, 1, 0, 1]


# -----------------------------------------
# Tests de validation de la prédiction
# -----------------------------------------

def test_empty_observed_sequence():
    with pytest.raises(ValueError):
        predict_bits([], [1, 1], 5)


def test_invalid_observed_sequence():
    with pytest.raises(ValueError):
        predict_bits([1, 0, 2], [1, 1], 5)


def test_insufficient_observed_bits():
    with pytest.raises(ValueError):
        predict_bits([1, 0], [1, 1, 0, 1], 5)


def test_invalid_polynomial():
    with pytest.raises(ValueError):
        predict_bits([1, 0, 1], [0, 1], 5)


def test_valid_prediction():
    observed = [1, 0, 1, 0, 0, 1, 1, 1, 0, 1]
    polynomial = [1, 1, 0, 1]

    predicted = predict_bits(observed, polynomial, 5)

    assert predicted == [0, 0, 1, 1, 1]
