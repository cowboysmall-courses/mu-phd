
from research.simulations.ising import beta, energy, ising_step, magnetization, plot_results_grid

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
    print("\tSimulation: The 2D Ising Model - Results")
    print("\n")

    EM = np.zeros(S)
    EE = np.zeros(S)
    EC = np.zeros(S)
    ES = np.zeros(S)

    for t in range(S):
        C = np.random.choice([-1, 1], size = (N, M))
        B = beta(T[t])

        # Equilibriate...
        for _ in range(I):
            ising_step(C, B)

        # Measure...
        ee = []
        em = []
        for _ in range(J):
            ising_step(C, B)
            ee.append(energy(C))
            em.append(magnetization(C))

        EE[t] = np.mean(ee)
        EM[t] = np.mean(em)
        EC[t] = np.var(ee) * B**2 * K
        ES[t] = np.var(em) * B

        print(f"\t{t + 1:>10} temperature steps...", end = "\r")

    print("\n\n")
    print("\t  completed temperature steps.   ")
    print("\n")

    R = {

        "Energy": ("$H$", EE),
        "Magnetization": ("$\\mathcal{M}$", abs(EM)),
        "Heat Capacity": ("$C_{V}$", EC),
        "Magnetic Susceptibility": ("$\\chi$", ES)
    }

    plot_results_grid(R, T, "experiment_03")
