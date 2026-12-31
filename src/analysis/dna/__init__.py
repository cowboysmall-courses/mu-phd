
from typing import List
from pathlib import Path
from seaborn.objects import Plot

from utils.statistics import construct_kde

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


STYLE = {"edgecolor": "gainsboro", "linewidth": 1}


def plot_xy(x: List[float], y: List[float], path:str, name: str, title: str = "Title", x_label: str = "X Label", y_label: str = "Y Label") -> None:
    Path(f"./output/analysis/dna/{path}").mkdir(parents = True, exist_ok = True)

    plt.style.use("ggplot")
    plt.subplots(figsize = (12, 5))

    plt.title(title)
    plt.grid(True)
    plt.xlabel(x_label)
    plt.ylabel(y_label)
    plt.plot(x, y, label = y_label, color = "C2")
    plt.legend()

    plt.savefig(f"./output/analysis/dna/{path}/{name}.png")
    plt.close()



def plot_result(energy: List[float], path:str, name: str, title: str = "Title") -> None:
    Path(f"./output/analysis/dna/{path}").mkdir(parents = True, exist_ok = True)

    plt.style.use("ggplot")
    plt.subplots(figsize = (12, 5))

    plt.title(title)
    plt.grid(True)
    plt.xlabel("Position")
    plt.ylabel("Energy")
    plt.plot(energy, label = "Energy", color = "C2")
    plt.legend()

    plt.savefig(f"./output/analysis/dna/{path}/s_{name}.png")
    plt.close()



def plot_results_together(results: List[List[float]], labels: List[str], path:str, name: str, title: str = "Title") -> None:
    Path(f"./output/analysis/dna/{path}").mkdir(parents = True, exist_ok = True)

    plt.style.use("ggplot")
    plt.subplots(figsize = (12, 5))

    plt.title(title)
    plt.grid(True)
    plt.xlabel("Position")
    plt.ylabel("Free Energy")
    for i, (result, label) in enumerate(zip(results, labels)):
        plt.plot(result, label = label, color = f"C{i + 1}")
    plt.legend()

    plt.savefig(f"./output/analysis/dna/{path}/o_{name}.png")
    plt.close()



def plot_results_separately(results: List[List[float]], labels: List[str], path:str, name: str, title: str = "Title") -> None:
    Path(f"./output/analysis/dna/{path}").mkdir(parents = True, exist_ok = True)

    size = len(results)

    plt.style.use("ggplot")
    fig, axes = plt.subplots(size, figsize = (12, size * 3))

    fig.suptitle(title)
    for result, label, ax in zip(results, labels, axes):
        ax.grid(True)
        ax.plot(result, label = label, color = "C2")
        ax.legend()

    plt.savefig(f"./output/analysis/dna/{path}/m_{name}.png")
    plt.close()



def plot_full_results(energy: List[float], label: str, path:str, name: str, title: str = "Title") -> None:
    Path(f"./output/analysis/dna/{path}").mkdir(parents = True, exist_ok = True)

    x, y = construct_kde(energy)

    plt.style.use("ggplot")
    fig, axes = plt.subplots(2, 2, figsize = (12, 6))

    fig.suptitle(title)

    axes[0, 0].grid(True)
    axes[0, 0].set_title("Boxplot")
    axes[0, 0].set(ylabel = None)
    axes[0, 0].set_yticklabels([])
    axes[0, 0].boxplot(energy, label = "Energy", orientation = "horizontal", tick_labels = [""])

    axes[0, 1].grid(True)
    axes[0, 1].set_title("Sorted")
    axes[0, 1].set_ylabel("Energy")
    axes[0, 1].plot(sorted(energy), label = "Energy", color = "C2")
    axes[0, 1].legend()

    axes[1, 0].grid(True)
    axes[1, 0].set_title("Distribution")
    axes[1, 0].set_ylabel("Density")
    # axes[1, 0].hist(energy, bins = 15, label = "Density", density = True, color = "C2", **STYLE)
    axes[1, 0].hist(energy, bins = int(max(energy) - min(energy) + 1), label = "Density", density = True, color = "C2", **STYLE)
    axes[1, 0].plot(x, y, label = "KDE", color = "C1")
    axes[1, 0].legend()

    axes[1, 1].grid(True)
    axes[1, 1].set_title("KDE")
    axes[1, 1].set_ylabel("Density")
    axes[1, 1].plot(x, y, label = "KDE", color = "C2")
    axes[1, 1].legend()

    fig.tight_layout()

    plt.savefig(f"./output/analysis/dna/{path}/h_{name}.png")
    plt.close()



def dist_result(energy: List[float], path:str, name: str, title: str = "Title") -> None:
    Path(f"./output/analysis/dna/{path}").mkdir(parents = True, exist_ok = True)

    sns.set_theme()
    # plt.style.use("ggplot")

    plt.subplots(figsize = (12, 5))
    Plot().layout(size = (12, 5))

    plt.title(title)
    plt.grid(True)
    plt.ylabel("Density")

    nrg = pd.DataFrame(energy, columns = ["Energy"])
    sns.displot(data = nrg, x = "Energy", kde = True)

    plt.savefig(f"./output/analysis/dna/{path}/d_{name}.png")
    plt.close()
