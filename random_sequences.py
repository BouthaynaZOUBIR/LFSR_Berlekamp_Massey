
import random


def generate_random_bits(length, rng=None):
    """
    Generate a random binary sequence.

    Parameters:
        length: number of bits
        rng: random number generator (optional)

    Returns:
        A list containing 0s and 1s.
    """

    if length < 0:
        raise ValueError("Length must be non-negative.")

    if rng is None:
        rng = random.Random()

    return [rng.getrandbits(1) for _ in range(length)]
