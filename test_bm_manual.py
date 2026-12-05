from lfsr import generate_lfsr
from berlekamp_massey import berlekamp_massey

seed = [1, 0, 1]
taps = [1, 3]

sequence = generate_lfsr(seed, taps, 20)

L, polynomial = berlekamp_massey(sequence)

print("Sequence:", sequence)
print("Linear complexity:", L)
print("Connection polynomial:", polynomial)