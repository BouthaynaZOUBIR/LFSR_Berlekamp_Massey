# LFSR Stream Cipher Analysis Using the Berlekamp-Massey Algorithm

**Reconstruction of Linear Feedback Shift Registers (LFSRs) using the Berlekamp-Massey algorithm over GF(2).**

[![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)](https://www.python.org/)
[![Tests](https://img.shields.io/badge/Tests-16%20passed-success)](https://github.com/BouthaynaZOUBIR/LFSR_Berlekamp_Massey)
[![Experiments](https://img.shields.io/badge/Experiments-1000-orange)](https://github.com/BouthaynaZOUBIR/LFSR_Berlekamp_Massey)

**GitHub Repository:** [BouthaynaZOUBIR/LFSR_Berlekamp_Massey](https://github.com/BouthaynaZOUBIR/LFSR_Berlekamp_Massey)

---

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [Objectives](#2-objectives)
3. [Theoretical Background](#3-theoretical-background)
4. [Project Features](#4-project-features)
5. [Project Architecture](#5-project-architecture)
6. [Technologies Used](#6-technologies-used)
7. [Installation](#7-installation)
8. [Execution](#8-execution)
9. [Experimental Methodology](#9-experimental-methodology)
10. [Experimental Results](#10-experimental-results)
11. [Visualizations](#11-visualizations)
12. [Automated Testing](#12-automated-testing)
13. [Limitations and Security Considerations](#13-limitations-and-security-considerations)
14. [References](#14-references)
15. [Author](#15-author)

---

## 1. Project Overview

This project explores the reconstruction of Linear Feedback Shift Registers (LFSRs) using the **Berlekamp-Massey algorithm**.

An LFSR is a sequential system that generates binary sequences through a linear recurrence relation.

The main purpose of this project is to:

- Generate binary sequences using LFSRs.
- Recover the shortest linear recurrence from an observed sequence.
- Determine the linear complexity and connection polynomial.
- Predict future bits using the recovered recurrence.
- Compare LFSR-generated sequences with random binary sequences.
- Analyze the evolution of linear complexity for different sequence lengths.

The implementation is developed in Python and operates over the finite field GF(2).

## 2. Objectives

The main objectives are:

- Implement an LFSR sequence generator.
- Implement the Berlekamp-Massey algorithm.
- Reconstruct the connection polynomial of an LFSR.
- Demonstrate the prediction of unseen sequence bits.
- Study different LFSR degrees: 10, 16, 32, 64 and 128.
- Evaluate the number of observed bits required for reconstruction.
- Compare the behavior of LFSR and random sequences.
- Generate linear complexity profiles and experimental graphs.
- Validate the implementation through automated tests.

## 3. Theoretical Background

### 3.1. Linear Feedback Shift Register (LFSR)

An LFSR generates a binary sequence according to a linear recurrence relation.

For example:

\[
s_n = s_{n-1} \oplus s_{n-3}
\]

Where:
- \(s_n\) is the newly generated bit.
- \(\oplus\) represents XOR.
- Previous bits are selected according to the feedback taps.

The initial state is called the seed.

### 3.2. Finite Field GF(2)

The implementation uses the binary finite field GF(2), whose elements are 0 and 1.

Addition is equivalent to the XOR operation:

| Operation | Result |
|---|---:|
| 0 XOR 0 | 0 |
| 0 XOR 1 | 1 |
| 1 XOR 0 | 1 |
| 1 XOR 1 | 0 |

### 3.3. Linear Complexity

The linear complexity \(L\) of a binary sequence is the length of the shortest LFSR capable of generating that sequence.

A low linear complexity indicates that the sequence can be represented by a short linear recurrence.

### 3.4. Berlekamp-Massey Algorithm

The Berlekamp-Massey algorithm determines the shortest linear recurrence capable of generating a finite binary sequence.

It calculates:

- The linear complexity \(L\).
- The connection polynomial.
- The recurrence relation.

Under the classical reconstruction assumptions, approximately \(2L\) consecutive bits are sufficient to determine an LFSR of linear complexity \(L\).

### 3.5. Prediction Principle

After recovering the connection polynomial, the program uses the corresponding recurrence to calculate subsequent bits.

The predicted sequence is then compared with the original hidden bits to evaluate the accuracy of reconstruction.

## 4. Project Features

The project includes the following functionalities:

- LFSR binary sequence generation.
- Berlekamp-Massey implementation over GF(2).
- Connection polynomial reconstruction.
- Linear complexity calculation.
- Prediction of future bits.
- Primitive polynomial verification.
- Random binary sequence generation.
- Repeated experimental evaluation.
- Comparison between LFSR and random sequences.
- Linear complexity profile calculation.
- Automatic graph generation.
- Automated unit testing.

## 5. Project Architecture

```text
LFSR_Berlekamp_Massey/
│
├── main.py
├── lfsr.py
├── berlekamp_massey.py
├── prediction.py
├── random_sequences.py
├── experiments.py
├── complexity_profile.py
├── visualization.py
├── primitive_check.py
│
├── tests/
│   ├── test_algorithms.py
│   └── test_validation.py
│
├── results/
│   ├── experiments.csv
│   ├── complexity_profile.csv
│   ├── bits_required.png
│   ├── lfsr_vs_random.png
│   ├── complexity_difference.png
│   ├── prediction_comparison.png
│   └── complexity_profile.png
│
├── requirements.txt
├── .gitignore
└── README.md
```

### Main Modules

| File | Responsibility |
|---|---|
| `lfsr.py` | Generates binary sequences using an LFSR. |
| `berlekamp_massey.py` | Implements the Berlekamp-Massey algorithm. |
| `prediction.py` | Predicts future bits using the recovered polynomial. |
| `random_sequences.py` | Generates random binary sequences. |
| `experiments.py` | Runs repeated experiments and calculates statistics. |
| `complexity_profile.py` | Computes and saves linear complexity profiles. |
| `visualization.py` | Generates experimental graphs. |
| `primitive_check.py` | Verifies polynomial irreducibility and primitivity. |
| `main.py` | Runs the complete demonstration and experimental workflow. |

## 6. Technologies Used

- **Python 3.11**
- **Matplotlib** – Data visualization.
- **SymPy** – Polynomial calculations and verification.
- **Pytest** – Automated testing.

## 7. Installation

### Prerequisites

- Python 3.11 or a compatible Python 3 version.
- Git.
- A terminal or IDE such as Visual Studio Code.

### Clone the repository

```bash
git clone https://github.com/BouthaynaZOUBIR/LFSR_Berlekamp_Massey.git
```

### Enter the project directory

```bash
cd LFSR_Berlekamp_Massey
```

### Create a virtual environment

```bash
python -m venv .venv
```

### Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Install dependencies

```bash
pip install -r requirements.txt
```

## 8. Execution

### Run the complete project

```bash
python main.py
```

This executes:

1. The basic LFSR demonstration.
2. Berlekamp-Massey reconstruction.
3. Future-bit prediction.
4. Experimental evaluation.
5. Linear complexity profile generation.
6. Graph generation.

### Run experiments only

```bash
python experiments.py
```

### Verify primitive polynomials

```bash
python primitive_check.py
```

### Generate visualizations

```bash
python visualization.py
```

### Run automated tests

```bash
python -m pytest tests -v
```

## 9. Experimental Methodology

The experiments study five LFSR degrees:

\[
L \in \{10,16,32,64,128\}
\]

For each degree, 100 trials are performed.

### 9.1. LFSR Experiment

Each trial follows these steps:

1. Generate a non-zero initial state.
2. Generate a binary sequence of length \(3L\).
3. Select the first \(2L\) bits as the observed sequence.
4. Keep the next \(L\) bits hidden.
5. Apply the Berlekamp-Massey algorithm.
6. Compare the recovered polynomial with the expected polynomial.
7. Predict the hidden bits.
8. Compare predicted bits with the original hidden sequence.

### 9.2. Reconstruction Checkpoints

The first successful reconstruction is evaluated at the following checkpoints:

\[
L,\quad 1.25L,\quad 1.5L,\quad 1.75L,\quad 2L
\]

The first checkpoint at which the expected connection polynomial is recovered is recorded.

**Note:** These checkpoints provide a sampled reconstruction analysis, not an exhaustive search for the exact minimum number of bits.

### 9.3. Random Sequence Experiment

For each LFSR trial, a corresponding random binary sequence of length \(3L\) is generated.

The sequence is divided into:

- An observed part of length \(2L\).
- A hidden part of length \(L\).

The Berlekamp-Massey algorithm is applied to the observed part, and the recovered recurrence is used to predict the hidden part.

The results are compared with those obtained from LFSR-generated sequences.

## 10. Experimental Results

The complete experimental evaluation contains:

- 500 LFSR trials.
- 500 random-sequence trials.
- 1,000 total simulations.

### 10.1. LFSR Reconstruction and Prediction

| LFSR Degree | Observed Bits | Reconstruction Rate | Prediction Rate |
|---:|---:|---:|---:|
| 10 | 20 | 100% | 100% |
| 16 | 32 | 100% | 100% |
| 32 | 64 | 100% | 100% |
| 64 | 128 | 100% | 100% |
| 128 | 256 | 100% | 100% |

### 10.2. First Successful Reconstruction Checkpoints

| Degree | First successful checkpoint distribution |
|---:|---|
| 10 | 1% at 15 bits, 15% at 18 bits, 84% at 20 bits |
| 16 | 100% at 32 bits |
| 32 | 100% at 64 bits |
| 64 | 100% at 128 bits |
| 128 | 100% at 256 bits |

For \(L=10\), the mean first successful checkpoint was:

\[
\bar{N}=19.65\text{ bits}
\]

For the other tested degrees, the mean first successful checkpoint was \(2L\).

### 10.3. Random Sequence Results

The measured mean linear complexities were:

| Degree L | Mean Random Complexity |
|---:|---:|
| 10 | 10.13 |
| 16 | 16.19 |
| 32 | 32.41 |
| 64 | 64.30 |
| 128 | 128.12 |

The exact prediction success rate for the random sequences was 0% in the 500 performed trials.

These results are empirical observations for the selected sequences and experimental settings.

## 11. Visualizations

The project generates five graphs.

### 11.1. Number of Bits Required According to L

Compares the mean first successful checkpoint with the theoretical reference \(2L\).

![Number of Bits Required](results/bits_required.png)

### 11.2. LFSR vs Random Sequence

Compares the linear complexity of LFSR-generated sequences with the mean complexity measured for random sequences.

![LFSR vs Random](results/lfsr_vs_random.png)

### 11.3. Complexity Difference

Displays the difference between random-sequence mean complexity and the LFSR degree.

![Complexity Difference](results/complexity_difference.png)

### 11.4. Prediction Performance Comparison

Compares exact prediction success rates for LFSR and random sequences.

![Prediction Comparison](results/prediction_comparison.png)

### 11.5. Linear Complexity Profile

Shows how linear complexity evolves as additional bits are included in the sequence.

![Linear Complexity Profile](results/complexity_profile.png)

## 12. Automated Testing

The project includes automated tests covering:

- LFSR configurations.
- Berlekamp-Massey reconstruction.
- Prediction correctness.
- Invalid initial states.
- Invalid taps.
- Empty sequences.
- Invalid binary inputs.
- Invalid connection polynomials.

The latest recorded test execution was:

```text
16 passed
```

To execute the tests again:

```bash
python -m pytest tests -v
```

## 13. Limitations and Security Considerations

This project focuses on the reconstruction of linear recurrence sequences.

The experiments do not constitute a complete cryptographic security evaluation.

A linear recurrence can be reconstructed from a sufficiently informative sequence, which explains why practical stream-cipher designs need additional cryptographic mechanisms to resist linear attacks.

Nonlinear filtering or combining functions can make simple linear reconstruction more difficult, but nonlinearity alone does not guarantee cryptographic security.

The experimental results are limited to the selected polynomial configurations, initial states, sequence lengths and number of trials.

## 14. References

1. J. L. Massey, **"Shift-Register Synthesis and BCH Decoding"**, IEEE Transactions on Information Theory, 1969.

2. A. J. Menezes, P. C. van Oorschot and S. A. Vanstone, **Handbook of Applied Cryptography**, Chapter 6.

## 15. Author

**Bouthayna ZOUBIR**

Cybersecurity and Networks Engineering Student

GitHub: [@BouthaynaZOUBIR](https://github.com/BouthaynaZOUBIR)

Project Repository: [LFSR_Berlekamp_Massey](https://github.com/BouthaynaZOUBIR/LFSR_Berlekamp_Massey)

---

*Academic project – LFSR Stream Cipher Analysis using the Berlekamp-Massey Algorithm.*