
from research.simulations.ising import beta, ising_step, plot_animation

import numpy as np


def main() -> None:
    I = 1000
    N = 64
    M = 64

    C = np.random.choice([-1, 1], size = (N, M))
    T = 0.5
    B = beta(T)

    print("\n")
    print("\tSimulation: The 2D Ising Model - Animation")
    print("\n")

    plot_animation(ising_step, [C, B], I, "2D Ising Model", "experiment_01")

    print("\n\n")
    print("\t  animation created.   ")
    print("\n")
