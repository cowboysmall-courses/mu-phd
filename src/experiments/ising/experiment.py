
from experiments.ising import delta_energy, energy, magnetization, plot_animation

import numpy as np


def main() -> None:
    K = 1.0
    T = 0.5
    B = 1.0 / (T * K)

    I = 2500000
    N = 64
    M = 64

    print("\n")
    print("\tSimulations: The 2D Ising Model")
    print("\n")

    C =  np.random.choice([-1, 1], size = (N, M))
    S = []
    for i in range(I):
        n = np.random.randint(0, N)
        m = np.random.randint(0, M)

        E = delta_energy(C, n, m)
        if E <= 0 or np.random.rand() < np.exp(-B * E):
            C[n, m] = -C[n, m]

        if (i + 1) % 1000 == 0:
            S.append(np.copy(C))
            print(f"\t{i + 1:>10} configurations...", end = "\r")


    print("\n\n")
    print("\t  completed configurations.   ")
    print("\n")

    plot_animation(S)
