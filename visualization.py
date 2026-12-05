
import csv
import os
import math
import matplotlib.pyplot as plt


# ============================================================
# 1. CSV READING
# ============================================================

def read_csv(filename):

    if not os.path.exists(filename):
        raise FileNotFoundError(
            f"File not found: {filename}"
        )

    with open(
        filename,
        "r",
        newline="",
        encoding="utf-8"
    ) as file:

        return list(csv.DictReader(file))


# ============================================================
# 2. GRAPH 1: NUMBER OF BITS REQUIRED
# ============================================================

def plot_bits_required(data):

    L_values = [
        int(row["L"])
        for row in data
    ]

    measured_bits = [
        float(row["mean_first_checkpoint_bits"])
        if row["mean_first_checkpoint_bits"] != ""
        else float("nan")
        for row in data
    ]

    theoretical_bits = [
        int(row["theoretical_2L"])
        for row in data
    ]

    plt.figure(figsize=(10, 6))

    plt.plot(
        L_values,
        measured_bits,
        marker="o",
        label="Mean first successful checkpoint"
    )

    plt.plot(
        L_values,
        theoretical_bits,
        marker="x",
        linestyle="--",
        label="Theoretical reference (2L)"
    )

    plt.xlabel("Linear complexity L")
    plt.ylabel("Number of observed bits")
    plt.title("Number of Bits Required According to L")

    plt.legend()
    plt.grid(True)

    plt.savefig(
        "results/bits_required.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


# ============================================================
# 3. GRAPH 2: LFSR VS RANDOM COMPLEXITY
# ============================================================

def plot_complexity_comparison(data):

    L_values = [
        int(row["L"])
        for row in data
    ]

    random_complexity = [
        float(row["random_mean_complexity"])
        for row in data
    ]

    plt.figure(figsize=(10, 6))

    plt.plot(
        L_values,
        L_values,
        marker="o",
        label="LFSR complexity"
    )

    plt.plot(
        L_values,
        random_complexity,
        marker="s",
        label="Random sequence mean complexity"
    )

    plt.xlabel("LFSR degree L")
    plt.ylabel("Linear complexity")

    plt.title("LFSR vs Random Sequence")

    plt.legend()
    plt.grid(True)

    plt.savefig(
        "results/lfsr_vs_random.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


# ============================================================
# 4. GRAPH 3: COMPLEXITY DIFFERENCE
# ============================================================

def plot_complexity_difference(data):

    L_values = [
        int(row["L"])
        for row in data
    ]

    differences = [
        float(row["random_mean_complexity"]) - int(row["L"])
        for row in data
    ]

    plt.figure(figsize=(10, 6))

    plt.bar(
        L_values,
        differences,
        width=0.35
    )

    plt.axhline(
        y=0,
        linestyle="--",
        label="Zero difference"
    )

    plt.xlabel("LFSR degree L")
    plt.ylabel("Random complexity - LFSR degree")

    plt.title("Difference Between Random and LFSR Complexity")

    plt.legend()
    plt.grid(axis="y")

    plt.savefig(
        "results/complexity_difference.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


# ============================================================
# 5. GRAPH 4: PREDICTION PERFORMANCE
# ============================================================

def plot_prediction_comparison(data):

    L_values = [
        int(row["L"])
        for row in data
    ]

    lfsr_rate = [
        float(row["lfsr_prediction_rate_pct"])
        for row in data
    ]

    random_rate = [
        float(row["random_prediction_rate_pct"])
        for row in data
    ]

    plt.figure(figsize=(10, 6))

    plt.plot(
        L_values,
        lfsr_rate,
        marker="o",
        label="LFSR prediction success"
    )

    plt.plot(
        L_values,
        random_rate,
        marker="s",
        label="Random prediction success"
    )

    plt.xlabel("Linear complexity L")
    plt.ylabel("Exact prediction success (%)")

    plt.title("Prediction Performance Comparison")

    plt.ylim(0, 105)

    plt.legend()
    plt.grid(True)

    plt.savefig(
        "results/prediction_comparison.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


# ============================================================
# 6. GRAPH 5: LINEAR COMPLEXITY PROFILE
# ============================================================

def plot_complexity_profile():

    profile_data = read_csv(
        "results/complexity_profile.csv"
    )

    n_values = [
        int(row["Number_of_bits"])
        for row in profile_data
    ]

    lfsr_profile = [
        int(row["LFSR_complexity"])
        for row in profile_data
    ]

    random_profile = [
        int(row["Random_complexity"])
        for row in profile_data
    ]

    plt.figure(figsize=(10, 6))

    plt.step(
        n_values,
        lfsr_profile,
        where="post",
        label="LFSR profile"
    )

    plt.step(
        n_values,
        random_profile,
        where="post",
        label="Random sequence profile"
    )

    plt.xlabel("Number of bits n")
    plt.ylabel("Linear complexity L(n)")

    plt.title("Linear Complexity Profile")

    plt.legend()
    plt.grid(True)

    plt.savefig(
        "results/complexity_profile.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


# ============================================================
# 7. GENERATE ALL GRAPHS
# ============================================================

def create_all_plots():

    os.makedirs("results", exist_ok=True)

    data = read_csv(
        "results/experiments.csv"
    )

    plot_bits_required(data)

    plot_complexity_comparison(data)

    plot_complexity_difference(data)

    plot_prediction_comparison(data)

    plot_complexity_profile()

    print("\nAll graphs generated successfully!")

    print("\nGenerated files:")

    print("- results/bits_required.png")
    print("- results/lfsr_vs_random.png")
    print("- results/complexity_difference.png")
    print("- results/prediction_comparison.png")
    print("- results/complexity_profile.png")


if __name__ == "__main__":
    create_all_plots()
