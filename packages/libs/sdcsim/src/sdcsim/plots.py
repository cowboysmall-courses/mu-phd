
from pathlib import Path

from typing import Dict, List

import matplotlib.pyplot as plt


def plot_result(hi: List[float], lo: List[float], steps: List[float], T: List[float], path:str, name: str, title: str = "Title") -> None:
    Path(f"./output/simulations/sdcsim/{path}").mkdir(parents = True, exist_ok = True)

    plt.style.use("ggplot")
    fig, ax1 = plt.subplots(figsize = (8, 5))

    plt.title(title, fontsize = "small")

    ax1.grid(True)
    ax1.set_xlabel("Time (Hours)", fontsize = "small")
    ax1.set_ylabel("Fluoresence",  fontsize = "small")
    ax1.set_ylim(-0.1, 1.1)
    ax1.plot(steps, hi, label = "High", color = "C2")
    ax1.plot(steps, lo, label = "Low",  color = "C3")
    ax1.legend()


    ax2 = ax1.twinx()
    ax2.grid(True)
    ax2.set_ylabel("Temperature", fontsize = "small", color = "C7")
    ax2.tick_params(axis = "y", labelsize = "small", colors = "C7")
    ax2.plot(steps, T, linestyle = "dashed", color = "C7")

    fig.tight_layout()

    plt.savefig(f"./output/simulations/sdcsim/{path}/{name}.png")
    plt.close()
