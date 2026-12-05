
from lfsr import generate_lfsr
from berlekamp_massey import berlekamp_massey
from prediction import predict_bits

# 1. Generate 40 bits using the original LFSR
original = generate_lfsr(
    [1, 0, 1],
    [1, 3],
    40
)

# 2. Split the sequence
observed = original[:20]
hidden = original[20:]

# 3. Reconstruct the LFSR
L, polynomial = berlekamp_massey(observed)

# 4. Predict the hidden bits
predicted = predict_bits(
    observed,
    polynomial,
    len(hidden)
)

# 5. Display results
print("Original sequence:", original)
print("Observed bits:", observed)
print("Hidden bits:", hidden)
print("Linear complexity:", L)
print("Connection polynomial:", polynomial)
print("Predicted bits:", predicted)
print("Prediction correct:", predicted == hidden)
