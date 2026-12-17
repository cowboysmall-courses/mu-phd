
from experiments.ising import beta, ising_step, plot_ising_states_separately

import numpy as np


def main() -> None:
    I = 1024
    N = 128
    M = 128

    C = np.random.choice([-1, 1], size = (N, M))
    T = 0.5
    B = beta(T)

    print("\n")
    print("\tSimulation: The 2D Ising Model")
    print("\n")

    J = {2, 4, 8, 16, 32, 64, 128, 256, 512, 1024}

    S = []
    for i in range(I):
        s = ising_step(C, N, M, B)
        if (i + 1) in J:
            S.append((i + 1, s))
        print(f"\t{i + 1:>10} steps...", end = "\r")

    print("\n\n")
    print("\t  completed steps.   ")
    print("\n")

    plot_ising_states_separately(S, "experiment_02")
