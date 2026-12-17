
from experiments.ising import beta, ising_step, plot_ising_states_animation

import numpy as np


def main() -> None:
    I = 2000
    N = 128
    M = 128

    C = np.random.choice([-1, 1], size = (N, M))
    T = 0.5
    B = beta(T)

    print("\n")
    print("\tSimulation: The 2D Ising Model")
    print("\n")

    S = []
    for i in range(I):
        S.append(ising_step(C, N, M, B))
        print(f"\t{i + 1:>10} steps...", end = "\r")

    print("\n\n")
    print("\t  completed steps.   ")
    print("\n")

    plot_ising_states_animation(S, "experiment_01")
