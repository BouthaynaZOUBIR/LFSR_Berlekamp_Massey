from lfsr import generate_lfsr

seed = [1, 0, 1]
taps = [1, 3]

sequence = generate_lfsr(seed, taps, 20)

print("Seed:", seed)
print("Taps:", taps)
print("Sequence:", sequence)
print("Length:", len(sequence))