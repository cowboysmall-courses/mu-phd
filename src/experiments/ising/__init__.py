
from typing import List
from pathlib import Path
from numpy.typing import NDArray
from matplotlib.animation import FuncAnimation

import numpy as np
import matplotlib.pyplot as plt



def beta(T: float, K: float = 1.0) -> float:
    return 1.0 / (T * K)


def neighbours(C: NDArray, r: int, c: int) -> float:
    N, M = C.shape
    return sum([C[(r - 1) % N, c], C[(r + 1) % N, c], C[r, (c + 1) % M], C[r, (c - 1) % M]])


def delta_energy(C: NDArray, r: int, c: int) -> float:
    return 2 * C[r, c] * neighbours(C, r, c)


def energy(C: NDArray) -> float:
    N, M = C.shape
    R = np.roll(C, 1, axis = 0) + np.roll(C, -1, axis = 0) + np.roll(C, 1, axis = 1) + np.roll(C, -1, axis = 1)
    return np.sum(-R * C) / (4 * N * M)


def magnetization(C: NDArray) -> float:
    N, M = C.shape
    return np.sum(C) / (N * M)


def ising_step(C: NDArray, N: int, M: int, B: float) -> NDArray:
    for _ in range(N):
        for _ in range(M):
            r = np.random.randint(0, N)
            c = np.random.randint(0, M)

            E = delta_energy(C, r, c)
            if E <= 0 or np.random.rand() < np.exp(-B * E):
                C[r, c] = -C[r, c]

    return np.copy(C)



def plot_animation(S: List[NDArray], name: str = "experiment", show: bool = False) -> None:
    Path("./output/experiments/ising").mkdir(parents = True, exist_ok = True)

    plt.style.use("ggplot")
    fig = plt.figure(figsize = (12, 5))

    def animate(I: int) -> None:
        fig.suptitle(f"Ising Model - Frame {I + 1}")

        plt.cla()
        plt.imshow(S[I], interpolation = "none")
        plt.gca().set_axis_off()

    anim = FuncAnimation(fig, animate, frames = len(S), interval = 100)
    anim.save(f"./output/experiments/ising/{name}.mp4", writer = "ffmpeg", fps = 30)

    if show:
        plt.show()

    plt.close()


def plot_temp(results: List[NDArray], temps: NDArray, labels: List[str], name: str = "experiment") -> None:
    Path("./output/experiments/ising").mkdir(parents = True, exist_ok = True)

    size = len(results)

    plt.style.use("ggplot")
    fig, axes = plt.subplots(size, figsize = (12, size * 4))

    fig.suptitle("Temperature Plots")
    for result, label, ax in zip(results, labels, axes):
        ax.set_xlabel("Temperature (T)")
        ax.set_ylabel(label)
        ax.plot(temps, result, label = label, color = "C2")
        ax.legend()

    plt.savefig(f"./output/experiments/ising/{name}.png")
    plt.close()
