
def berlekamp_massey(sequence):

    if any(bit not in (0, 1) for bit in sequence):
        raise ValueError("Sequence must contain only 0 and 1.")

    n = len(sequence)

    C = [0] * (n + 1)
    B = [0] * (n + 1)

    C[0] = 1
    B[0] = 1

    L = 0
    m = -1

    for N in range(n):

        # Calculate discrepancy
        d = sequence[N]

        for i in range(1, L + 1):
            d ^= C[i] & sequence[N - i]

        if d == 0:
            continue

        T = C.copy()
        shift = N - m

        # Update connection polynomial
        for j in range(n + 1 - shift):
            C[j + shift] ^= B[j]

        if 2 * L <= N:
            L = N + 1 - L
            B = T
            m = N

    return L, C[:L + 1]