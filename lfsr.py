
def generate_lfsr(seed, taps, n_bits):

    if not seed or any(bit not in (0, 1) for bit in seed):
        raise ValueError("Seed must contain only 0 and 1.")

    if not any(seed):
        raise ValueError("All-zero seed is not allowed.")

    if not taps or any(tap < 1 or tap > len(seed) for tap in taps):
        raise ValueError("Invalid taps.")

    if n_bits < len(seed):
        raise ValueError("n_bits must be >= seed length.")

    sequence = list(seed)

    while len(sequence) < n_bits:

        new_bit = 0

        for tap in taps:
            new_bit ^= sequence[-tap]

        sequence.append(new_bit)

    return sequence