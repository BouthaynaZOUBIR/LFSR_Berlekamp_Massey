
from lfsr import generate_lfsr
from berlekamp_massey import berlekamp_massey
from prediction import predict_bits


# 1. Configuration du LFSR original
seed = [1, 0, 1]
taps = [1, 3]

# On génère une seule séquence de 60 bits
original = generate_lfsr(seed, taps, 60)


# 2. Définition des segments à tester
# Format : (position de départ, nombre de bits observés, nombre de bits à prédire)

segments = [
    (0, 6, 10),
    (5, 10, 10),
    (10, 15, 10),
    (20, 20, 10)
]


# 3. Tester automatiquement chaque segment
print("=" * 60)
print("       TEST AUTOMATIQUE DE PLUSIEURS SEGMENTS")
print("=" * 60)

success = 0
total = len(segments)

for index, (start, observed_length, prediction_length) in enumerate(segments, start=1):

    print(f"\n--- Segment {index} ---")

    # Extraire les bits observés
    observed = original[start : start + observed_length]

    # Extraire les bits cachés qui suivent
    hidden_start = start + observed_length
    hidden = original[hidden_start : hidden_start + prediction_length]

    if len(observed) != observed_length or len(hidden) != prediction_length:
        print("Test impossible : segment hors de la séquence.")
        continue

    # Retrouver le polynôme avec Berlekamp-Massey
    L, polynomial = berlekamp_massey(observed)

    # Prédire les bits cachés
    predicted = predict_bits(observed, polynomial, prediction_length)

    # Comparer la prédiction avec les vrais bits
    correct = predicted == hidden

    if correct:
        success += 1

    # Afficher les résultats
    print("Position de départ :", start)
    print("Nombre de bits observés :", len(observed))
    print("Observed :", observed)
    print("Hidden   :", hidden)
    print("Complexité linéaire :", L)
    print("Polynôme retrouvé :", polynomial)
    print("Prédiction :", predicted)
    print("Prédiction correcte :", correct)


# 4. Bilan général
print("\n" + "=" * 60)
print("                 BILAN DES TESTS")
print("=" * 60)
print(f"Tests réussis : {success}/{total}")
print(f"Tests échoués ou impossibles : {total - success}/{total}")
