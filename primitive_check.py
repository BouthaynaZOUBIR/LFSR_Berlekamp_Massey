
import sympy as sp


PRIMITIVE_TAPS = {
    10: [3, 10],
    16: [2, 3, 5, 16],
    32: [1, 27, 28, 32],
    64: [1, 3, 4, 64],
    128: [1, 2, 7, 128]
}


def polynomial_mod(a, f):
    degree_f = f.bit_length() - 1

    while a and a.bit_length() - 1 >= degree_f:
        shift = (a.bit_length() - 1) - degree_f
        a ^= f << shift

    return a


def polynomial_multiply_mod(a, b, f):
    result = 0

    while b:
        if b & 1:
            result ^= a

        b >>= 1
        a <<= 1
        a = polynomial_mod(a, f)

    return result


def polynomial_power_mod(a, exponent, f):
    result = 1

    while exponent:
        if exponent & 1:
            result = polynomial_multiply_mod(result, a, f)

        a = polynomial_multiply_mod(a, a, f)
        exponent >>= 1

    return result


def polynomial_gcd(a, b):
    while b:
        remainder = a
        degree_b = b.bit_length() - 1

        while remainder and remainder.bit_length() - 1 >= degree_b:
            shift = remainder.bit_length() - 1 - degree_b
            remainder ^= b << shift

        a, b = b, remainder

    return a


def is_irreducible(f):
    degree = f.bit_length() - 1
    x = 2

    if polynomial_power_mod(x, 2 ** degree, f) != x:
        return False

    for q in sp.factorint(degree):
        value = polynomial_power_mod(
            x, 2 ** (degree // q), f
        ) ^ x

        if polynomial_gcd(value, f) != 1:
            return False

    return True


def is_primitive(f):
    degree = f.bit_length() - 1

    if not is_irreducible(f):
        return False

    order = 2 ** degree - 1

    if polynomial_power_mod(2, order, f) != 1:
        return False

    for q in sp.factorint(order):
        if polynomial_power_mod(2, order // q, f) == 1:
            return False

    return True


def main():
    print("=" * 60)
    print("PRIMITIVE POLYNOMIAL VERIFICATION")
    print("=" * 60)

    for degree, taps in PRIMITIVE_TAPS.items():

        polynomial = 1

        for tap in taps:
            polynomial |= 1 << tap

        irreducible = is_irreducible(polynomial)
        primitive = is_primitive(polynomial)

        print(f"\nDegree L = {degree}")
        print("Taps:", taps)
        print("Irreducible:", irreducible)
        print("Primitive:", primitive)

    print("\nVerification completed.")


if __name__ == "__main__":
    main()
