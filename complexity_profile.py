
import csv
import os
import random

from lfsr import generate_lfsr
from berlekamp_massey import berlekamp_massey
from random_sequences import generate_random_bits
from experiments import PRIMITIVE_TAPS


def compute_complexity_profile(sequence):

    profile = []

    for n in range(1, len(sequence) + 1):

        prefix = sequence[:n]

        L, polynomial = berlekamp_massey(prefix)

        profile.append(L)

    return profile


def save_complexity_profile(L=10, length=None):

    if length is None:
        length = 4 * L

    taps = PRIMITIVE_TAPS[L]

    # Generate an LFSR sequence
    seed = [1, 0, 1, 1, 0, 1, 0, 0, 1, 1]

    lfsr_sequence = generate_lfsr(
        seed,
        taps,
        length
    )

    # Generate a random sequence
    rng = random.Random(2026)

    random_sequence = generate_random_bits(
        length,
        rng
    )

    # Calculate both profiles
    lfsr_profile = compute_complexity_profile(
        lfsr_sequence
    )

    random_profile = compute_complexity_profile(
        random_sequence
    )

    os.makedirs("results", exist_ok=True)

    output_file = "results/complexity_profile.csv"

    with open(output_file, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Number_of_bits",
            "LFSR_complexity",
            "Random_complexity"
        ])

        for i in range(length):

            writer.writerow([
                i + 1,
                lfsr_profile[i],
                random_profile[i]
            ])

    print("Complexity profile saved in:", output_file)

    return lfsr_profile, random_profile
