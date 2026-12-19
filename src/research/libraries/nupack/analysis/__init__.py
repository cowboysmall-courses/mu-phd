
from typing import List
from pathlib import Path

import matplotlib.pyplot as plt


def plot_result(x: List[float], y: List[float], path:str, name: str, title: str = "Title") -> None:
    Path(f"./output/research/libraries/nupack/{path}").mkdir(parents = True, exist_ok = True)

    plt.style.use("ggplot")
    plt.subplots(figsize = (12, 5))

    plt.title(title)
    plt.grid(True)
    plt.xlabel("Temperature")
    plt.ylabel("D(Energy)")
    plt.plot(x, y, label = "Energy", color = "C2")
    plt.legend()

    plt.savefig(f"./output/research/libraries/nupack/{path}/{name}.png")
    plt.close()
