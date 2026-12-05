
def predict_bits(observed, polynomial, n_bits):

    if not observed:
        raise ValueError("Observed sequence cannot be empty.")

    if any(bit not in (0, 1) for bit in observed):
        raise ValueError("Sequence must contain only 0 and 1.")

    L = len(polynomial) - 1

    if L == 0:
        if any(observed):
            raise ValueError("Inconsistent zero-degree polynomial.")
        return [0] * n_bits

    if len(observed) < L:
        raise ValueError("Not enough observed bits.")

    if polynomial[0] != 1:
        raise ValueError("Invalid connection polynomial.")

    sequence = list(observed)

    for _ in range(n_bits):

        new_bit = 0

        for i in range(1, L + 1):
            new_bit ^= polynomial[i] & sequence[-i]

        sequence.append(new_bit)

    return sequence[len(observed):]