
from lfsr import generate_lfsr
from berlekamp_massey import berlekamp_massey
from prediction import predict_bits

from experiments import (
    PRIMITIVE_TAPS,
    expected_connection_polynomial
)


def test_all_lfsr_configurations():

    for L, taps in PRIMITIVE_TAPS.items():

        seed = [1] * L

        sequence = generate_lfsr(
            seed,
            taps,
            2 * L + 10
        )

        observed = sequence[:2 * L]

        recovered_L, recovered_poly = berlekamp_massey(
            observed
        )

        expected_poly = expected_connection_polynomial(
            L,
            taps
        )

        assert recovered_L == L
        assert recovered_poly == expected_poly


def test_prediction_for_all_configurations():

    for L, taps in PRIMITIVE_TAPS.items():

        seed = [1] * L

        sequence = generate_lfsr(
            seed,
            taps,
            2 * L + 10
        )

        observed = sequence[:2 * L]
        hidden = sequence[2 * L:]

        recovered_L, polynomial = berlekamp_massey(
            observed
        )

        predicted = predict_bits(
            observed,
            polynomial,
            len(hidden)
        )

        assert predicted == hidden


def test_all_zero_seed_is_rejected():

    try:
        generate_lfsr(
            [0, 0, 0],
            [1, 3],
            10
        )
    except ValueError:
        return

    assert False, "An all-zero seed should be rejected."
