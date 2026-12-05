
import csv
import os
import math
import random

from lfsr import generate_lfsr
from berlekamp_massey import berlekamp_massey
from prediction import predict_bits
from random_sequences import generate_random_bits


# ============================================================
# 1. LFSR CONFIGURATIONS
# ============================================================

PRIMITIVE_TAPS = {
    10: [3, 10],
    16: [2, 3, 5, 16],
    32: [1, 27, 28, 32],
    64: [1, 3, 4, 64],
    128: [1, 2, 7, 128]
}


# ============================================================
# 2. HELPER FUNCTIONS
# ============================================================

def expected_connection_polynomial(L, taps):
    """
    Build the expected connection polynomial
    using the project's tap convention.
    """
    polynomial = [0] * (L + 1)
    polynomial[0] = 1

    for tap in taps:
        polynomial[tap] = 1

    return polynomial


def generate_seed(L, rng):
    """Generate a non-zero initial LFSR state."""

    seed = [rng.getrandbits(1) for _ in range(L)]

    if not any(seed):
        seed[-1] = 1

    return seed


def get_checkpoints(L):
    """Return the observation lengths tested."""

    return sorted({
        L,
        math.ceil(1.25 * L),
        math.ceil(1.50 * L),
        math.ceil(1.75 * L),
        2 * L
    })


def find_first_checkpoint_bits(sequence, L, expected_poly):
    """
    Find the first tested checkpoint at which
    Berlekamp-Massey recovers the expected polynomial.
    """

    checkpoints = get_checkpoints(L)

    for n in checkpoints:

        _, recovered_poly = berlekamp_massey(sequence[:n])

        if recovered_poly == expected_poly:
            return n

    return None


# ============================================================
# 3. MAIN EXPERIMENT
# ============================================================

def run_experiments(trials=100):

    if not isinstance(trials, int) or trials <= 0:
        raise ValueError("The number of trials must be a positive integer.")

    rng = random.Random(20261205)

    results = []

    os.makedirs("results", exist_ok=True)

    for L, taps in PRIMITIVE_TAPS.items():

        print("\n" + "=" * 60)
        print(f"EXPERIMENT FOR L = {L}")
        print("=" * 60)

        expected_poly = expected_connection_polynomial(L, taps)
        checkpoints = get_checkpoints(L)

        # ----------------------------------------------------
        # LFSR statistics
        # ----------------------------------------------------

        checkpoint_counts = {
            checkpoint: 0
            for checkpoint in checkpoints
        }

        lfsr_recovery_success = 0
        lfsr_prediction_success = 0
        no_checkpoint_success = 0

        checkpoint_bits_values = []

        # ----------------------------------------------------
        # Random sequence statistics
        # ----------------------------------------------------

        random_complexities = []
        random_prediction_success = 0

        # ====================================================
        # 100 TRIALS
        # ====================================================

        for trial in range(trials):

            # ------------------------------------------------
            # A. LFSR EXPERIMENT
            # ------------------------------------------------

            seed = generate_seed(L, rng)

            original = generate_lfsr(
                seed,
                taps,
                3 * L
            )

            observed = original[:2 * L]
            hidden = original[2 * L:3 * L]

            # Recover the LFSR
            recovered_L, recovered_poly = berlekamp_massey(
                observed
            )

            if recovered_poly == expected_poly:
                lfsr_recovery_success += 1

            # Predict hidden bits
            predicted = predict_bits(
                observed,
                recovered_poly,
                len(hidden)
            )

            if predicted == hidden:
                lfsr_prediction_success += 1

            # Find first successful checkpoint
            first_checkpoint = find_first_checkpoint_bits(
                original,
                L,
                expected_poly
            )

            if first_checkpoint is not None:

                checkpoint_counts[first_checkpoint] += 1
                checkpoint_bits_values.append(first_checkpoint)

            else:
                no_checkpoint_success += 1

            # ------------------------------------------------
            # B. RANDOM SEQUENCE EXPERIMENT
            # ------------------------------------------------

            random_sequence = generate_random_bits(
                3 * L,
                rng
            )

            random_observed = random_sequence[:2 * L]
            random_hidden = random_sequence[2 * L:3 * L]

            random_L, random_poly = berlekamp_massey(
                random_observed
            )

            random_complexities.append(random_L)

            random_predicted = predict_bits(
                random_observed,
                random_poly,
                len(random_hidden)
            )

            if random_predicted == random_hidden:
                random_prediction_success += 1

        # ====================================================
        # 4. CALCULATE STATISTICS
        # ====================================================

        mean_checkpoint_bits = (
            sum(checkpoint_bits_values) / len(checkpoint_bits_values)
            if checkpoint_bits_values
            else None
        )

        mean_random_complexity = (
            sum(random_complexities) / trials
        )

        lfsr_recovery_rate = (
            lfsr_recovery_success / trials * 100
        )

        lfsr_prediction_rate = (
            lfsr_prediction_success / trials * 100
        )

        random_prediction_rate = (
            random_prediction_success / trials * 100
        )

        # ====================================================
        # 5. BUILD RESULT ROW
        # ====================================================

        row = {
            "L": L,
            "theoretical_2L": 2 * L,

            "mean_first_checkpoint_bits": (
                mean_checkpoint_bits
                if mean_checkpoint_bits is not None
                else ""
            ),

            "lfsr_recovery_rate_pct": lfsr_recovery_rate,
            "lfsr_prediction_rate_pct": lfsr_prediction_rate,

            "random_mean_complexity": mean_random_complexity,
            "random_prediction_rate_pct": random_prediction_rate,

            "checkpoint_success_count": len(checkpoint_bits_values),
            "no_checkpoint_success_count": no_checkpoint_success,

            "trials": trials
        }

        # Add checkpoint distribution columns
        for checkpoint in checkpoints:

            count = checkpoint_counts[checkpoint]

            row[f"first_success_at_{checkpoint}_bits"] = count

            row[f"first_success_at_{checkpoint}_pct"] = (
                count / trials * 100
            )

        results.append(row)

        # ====================================================
        # 6. DISPLAY RESULTS
        # ====================================================

        print("Expected polynomial:", expected_poly)

        print("\nFirst successful checkpoint distribution:")

        for checkpoint in checkpoints:

            count = checkpoint_counts[checkpoint]

            percentage = count / trials * 100

            print(
                f"{checkpoint} bits: "
                f"{count}/{trials} trials "
                f"({percentage:.2f}%)"
            )

        print("\nTrials without successful checkpoint:",
              no_checkpoint_success)

        print("Average first successful checkpoint:",
              mean_checkpoint_bits)

        print("LFSR recovery rate:",
              f"{lfsr_recovery_rate:.2f}%")

        print("LFSR prediction success:",
              f"{lfsr_prediction_rate:.2f}%")

        print("Random mean complexity:",
              f"{mean_random_complexity:.2f}")

        print("Random prediction success:",
              f"{random_prediction_rate:.2f}%")

    # ========================================================
    # 7. SAVE CSV RESULTS
    # ========================================================

    output_file = "results/experiments.csv"

    # Collect ALL columns from ALL degrees
    fieldnames = list(dict.fromkeys(
        key
        for row in results
        for key in row.keys()
    ))

    with open(
        output_file,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames,
            restval=""
        )

        writer.writeheader()
        writer.writerows(results)

    print("\n" + "=" * 60)
    print("EXPERIMENTS COMPLETED SUCCESSFULLY")
    print("=" * 60)

    print("Total LFSR trials:", trials * len(PRIMITIVE_TAPS))
    print("Total random trials:", trials * len(PRIMITIVE_TAPS))
    print("Results saved in:", output_file)

    return results


# ============================================================
# 8. DIRECT EXECUTION
# ============================================================

if __name__ == "__main__":
    run_experiments(trials=100)
