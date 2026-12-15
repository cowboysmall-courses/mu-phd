

from typing import List
from numpy.typing import NDArray
from matplotlib.animation import FuncAnimation

import numpy as np
import matplotlib.pyplot as plt


def plot_animation(S: List[NDArray]) -> None:
    plt.style.use("ggplot")
    fig = plt.figure()
    def animate(I: int) -> None:
        fig.suptitle(f"Ising Model - Frame {I + 1}")

        plt.cla()
        plt.imshow(S[I], interpolation = "none")
        plt.gca().set_axis_off()

    anim = FuncAnimation(fig, animate, frames = len(S), interval = 100)
    anim.save("./output/experiments/ising/experiment.mp4", writer = "ffmpeg", fps = 30)


def NN(C: NDArray, r: int, c: int) -> float:
    N, M = C.shape
    return sum([C[(r - 1) % N, c], C[(r + 1) % N, c], C[r, (c + 1) % M], C[r, (c - 1) % M]])


def delta_E(C: NDArray, r: int, c: int) -> float:
    return 2 * C[r, c] * NN(C, r, c)


def main() -> None:
    K = 1.0
    T = 0.5
    B = 1.0 / (T * K)

    I = 2500000
    N = 64
    M = 64
    D = N * M

    print("\n")
    print("\tSimulations: The 2D Ising Model")
    print("\n")

    C =  np.random.choice([-1, 1], size = (N, M))
    S = []
    for i in range(I):
        n = np.random.randint(0, N)
        m = np.random.randint(0, M)

        E = delta_E(C, n, m)
        if E < 0 or np.random.rand() < np.exp(-E * B):
            C[n, m] *= -1

        if (i + 1) % 1000 == 0:
            S.append(np.copy(C))
            print(f"\t{i + 1:>10} configurations...", end = "\r")

        if abs(np.concatenate(C).sum()) == D:
            break

    print("\n\n")
    print("\t  completed configurations.   ")
    print("\n")

    plot_animation(S)
