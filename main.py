
from lfsr import generate_lfsr
from berlekamp_massey import berlekamp_massey
from prediction import predict_bits

from experiments import run_experiments
from complexity_profile import save_complexity_profile
from visualization import create_all_plots


def run_basic_demo():

    print("\n" + "=" * 60)
    print("BASIC LFSR AND BERLEKAMP-MASSEY DEMONSTRATION")
    print("=" * 60)

    original = generate_lfsr(
        seed=[1, 0, 1],
        taps=[1, 3],
        n_bits=40
    )

    observed = original[:20]
    hidden = original[20:]

    L, polynomial = berlekamp_massey(observed)

    predicted = predict_bits(
        observed,
        polynomial,
        len(hidden)
    )

    print("Original sequence:", original)
    print("Observed bits:", observed)
    print("Hidden bits:", hidden)
    print("Linear complexity:", L)
    print("Connection polynomial:", polynomial)
    print("Predicted bits:", predicted)
    print("Prediction correct:", predicted == hidden)


def run_advanced_experiments():

    print("\n" + "=" * 60)
    print("ADVANCED EXPERIMENTS")
    print("=" * 60)

    run_experiments(trials=100)

    save_complexity_profile(
        L=10,
        length=40
    )

    create_all_plots()


def main():

    run_basic_demo()

    run_advanced_experiments()

    print("\n" + "=" * 60)
    print("ALL PROJECT EXPERIMENTS COMPLETED")
    print("Check the results/ folder.")
    print("=" * 60)


if __name__ == "__main__":
    main()
