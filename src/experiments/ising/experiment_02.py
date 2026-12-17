
from experiments.ising import beta, energy, ising_step, magnetization, plot_temp

import numpy as np


def main() -> None:
    S = 100
    K = 1.0
    T = np.linspace(1, 10, S)

    I = 1000
    J = 1000
    N = 16
    M = 16

    print("\n")
    print("\tSimulation: The 2D Ising Model")
    print("\n")

    A = np.zeros(S)
    E = np.zeros(S)
    H = np.zeros(S)
    K = np.zeros(S)

    for t in range(S):
        C = np.random.choice([-1, 1], size = (N, M))
        B = beta(T[t])

        for i in range(I):
            ising_step(C, N, M, B)

        e1 = 0
        e2 = 0
        m1 = 0
        m2 = 0
        for j in range(J):
            ising_step(C, N, M, B)
            e0  = energy(C)
            m0  = magnetization(C)
            e1 += e0    / J
            e2 += e0**2 / J
            m1 += m0    / J
            m2 += m0**2 / J

        A[t] = m1
        E[t] = e1
        H[t] = (e2 - e1**2) * B**2
        K[t] = (m2 - m1**2) * B

        print(f"\t{t + 1:>10} time steps...", end = "\r")

    print("\n\n")
    print("\t  completed time steps.   ")
    print("\n")

    plot_temp([E, abs(A), H, K], T, ["Energy", "Magnetization", "Heat Capacity", "Susceptibility"], "experiment_02")
