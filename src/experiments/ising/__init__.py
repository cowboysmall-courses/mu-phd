
from typing import Dict, List, Tuple
from pathlib import Path
from numpy.typing import NDArray
from matplotlib.animation import FuncAnimation

import numpy as np
import matplotlib.pyplot as plt
import math



def beta(T: float, K: float = 1.0) -> float:
    return 1.0 / (T * K)


def neighbours(C: NDArray, r: int, c: int) -> float:
    N, M = C.shape
    return sum([C[(r - 1) % N, c], C[(r + 1) % N, c], C[r, (c + 1) % M], C[r, (c - 1) % M]])


def delta_energy(C: NDArray, r: int, c: int) -> float:
    return 2 * C[r, c] * neighbours(C, r, c)


def energy(C: NDArray) -> float:
    R = np.roll(C, 1, axis = 0) + np.roll(C, -1, axis = 0) + np.roll(C, 1, axis = 1) + np.roll(C, -1, axis = 1)
    return np.sum(-R * C) / (4 * math.prod(C.shape))


def magnetization(C: NDArray) -> float:
    return np.sum(C) / math.prod(C.shape)


def accept(E: float, B: float) -> bool:
    return np.random.rand() < min(1, np.exp(-B * E))


def ising_step(C: NDArray, N: int, M: int, B: float) -> NDArray:
    for _ in range(N * M):
        r = np.random.randint(0, N)
        c = np.random.randint(0, M)

        if accept(delta_energy(C, r, c), B):
            C[r, c] = -C[r, c]

    return np.copy(C)






def plot_ising_animation(S: List[NDArray], name: str = "experiment", show: bool = False) -> None:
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


def plot_ising_results(results: Dict[str, Tuple[str, NDArray]], temps: NDArray, name: str = "experiment") -> None:
    Path("./output/experiments/ising").mkdir(parents = True, exist_ok = True)

    plt.style.use("ggplot")
    fig, axes = plt.subplots(2, 2, figsize = (12, 6))

    fig.suptitle("Ising Model - Results")

    for i, k in enumerate(results):
        axes[i // 2, i % 2].set_title(k, fontsize = "small")
        axes[i // 2, i % 2].set_xlabel("$T$", fontsize = "small")
        axes[i // 2, i % 2].set_ylabel(results[k][0], fontsize = "small")
        axes[i // 2, i % 2].plot(temps, results[k][1], label = results[k][0], color = "C2")
        axes[i // 2, i % 2].axvline(x = 2.269, color = "red", label = "$T_{c}$")
        axes[i // 2, i % 2].legend(fontsize = "small")

    fig.tight_layout()

    plt.savefig(f"./output/experiments/ising/{name}.png")
    plt.close()
