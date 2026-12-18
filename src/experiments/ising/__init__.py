
from typing import Any, Callable, Dict, List, Tuple
from pathlib import Path
from numpy.typing import NDArray
from matplotlib.animation import FuncAnimation

import numpy as np
import matplotlib.pyplot as plt
import math



def beta(T: float, K_B: float = 1.0) -> float:
    """

        computes the beta

        Parameters
        ----------
        T: Temperature
            the Temperature
        K: Boltzmann Constant
            the Boltzmann Constant

        Returns
        -------
        float
            the calculated beta

    """
    return 1.0 / (T * K_B)


def neighbours(C: NDArray, r: int, c: int) -> float:
    """

        calculates the sum of the energies of the nearest neighbours of a position

        Parameters
        ----------
        C: Configuration
            the configuration matrix
        r: row
            the row within the configuration matrix
        c: column
            the column within the configuration matrix

        Returns
        -------
        float
            the sum of the energies of the nearest neighbours

    """
    N, M = C.shape
    return sum([C[(r - 1) % N, c], C[(r + 1) % N, c], C[r, (c + 1) % M], C[r, (c - 1) % M]])


def delta_energy(C: NDArray, r: int, c: int) -> float:
    """

        calculates the change of energy resulting from flipping the spin of a position

        Parameters
        ----------
        C: Configuration
            the configuration matrix
        r: row
            the row within the configuration matrix
        c: column
            the column within the configuration matrix

        Returns
        -------
        float
            the change of energy

    """
    return 2 * C[r, c] * neighbours(C, r, c)


def energy(C: NDArray) -> float:
    """

        calculates the energy of the configuration

        Parameters
        ----------
        C: Configuration
            the configuration matrix

        Returns
        -------
        float
            the energy of the configuration

    """
    R = np.roll(C, 1, axis = 0) + np.roll(C, -1, axis = 0) + np.roll(C, 1, axis = 1) + np.roll(C, -1, axis = 1)
    return np.sum(-R * C) / (4 * math.prod(C.shape))


def magnetization(C: NDArray) -> float:
    """

        calculates the magnetization of the configuration

        Parameters
        ----------
        C: Configuration
            the configuration matrix

        Returns
        -------
        float
            the magnetization of the configuration

    """
    return np.sum(C) / math.prod(C.shape)


def accept(E: float, B: float) -> bool:
    """

        the Metropolis-Hastings acceptance criteria

        Parameters
        ----------
        E: Energy
            the energy
        B: Beta
            the current beta(T, K_B)

        Returns
        -------
        bool
            accepted with the calculated probability

    """
    # return np.random.rand() < min(1, np.exp(-B * E))
    return E <= 0 or np.random.rand() < np.exp(-B * E)





def ising_step(C: NDArray, B: float) -> NDArray:
    """

        Ising Model step

        Parameters
        ----------
        C: Configuration
            the configuration matrix
        N: rows
            the number of rows within the configuration matrix
        M: columns
            the number of columns within the configuration matrix
        B: Beta
            the current beta(T, K_B)

        Returns
        -------
        NDArray
            the updated configuration matrix

    """
    for _ in range(math.prod(C.shape)):
        r = np.random.randint(0, C.shape[0])
        c = np.random.randint(0, C.shape[1])

        if accept(delta_energy(C, r, c), B):
            C[r, c] = -C[r, c]

    return np.copy(C)








def plot_states_grid(states: List[NDArray], name: str = "experiment") -> None:
    Path("./output/experiments/ising").mkdir(parents = True, exist_ok = True)

    size = len(states)

    plt.style.use("ggplot")
    fig, axes = plt.subplots(math.ceil(size / 4), 4, figsize = (8, math.ceil(size / 4) * 2))

    fig.suptitle("Ising Model - Sweeps")

    for i, s in enumerate(states):
        axes[i // 4, i % 4].set_title(f"Sweep {s[0]}", fontsize = "small")
        axes[i // 4, i % 4].imshow(s[1], interpolation = "none")

    for i in range(math.ceil(size / 4) * 4):
        axes[i // 4, i % 4].axis("off")

    fig.tight_layout()

    plt.savefig(f"./output/experiments/ising/{name}.png")
    plt.close()


def plot_results_grid(results: Dict[str, Tuple[str, NDArray]], temps: NDArray, name: str = "experiment") -> None:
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






def plot_animation(func: Callable[..., Any], args: List[Any], frames: int, title: str = "Title", name: str = "experiment") -> None:
    Path("./output/experiments/ising").mkdir(parents = True, exist_ok = True)

    plt.style.use("ggplot")
    fig = plt.figure(figsize = (12, 12))

    def animate(i: int) -> None:
        fig.suptitle(f"{title} - Frame {i + 1}")

        plt.cla()
        plt.imshow(func(*args), interpolation = "none")
        plt.gca().set_axis_off()

        print(f"\t{i + 1:>10} frames...", end = "\r")

    anim = FuncAnimation(fig, animate, frames = frames, interval = 100)
    anim.save(f"./output/experiments/ising/{name}.mp4", writer = "ffmpeg", fps = 30)
    plt.close()

