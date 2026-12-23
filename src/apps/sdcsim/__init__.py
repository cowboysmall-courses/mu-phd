
from utils.dna import reverse_complement
from utils.simulations import Simulation

from pathlib import Path
from typing import Dict, List, LiteralString, Tuple

from apps.sdcsim.thermodynamics import energy, beta, k_f, u_0

import matplotlib.pyplot as plt
import numpy as np

import logging


class SDCSimulation(Simulation):

    def __init__(self, scaffold: List[LiteralString], scaffold_concentration: int, tileset: List[List[Tuple]], solution: List[int], iterations: int, timesteps: int, duration: int = 4):
        super().__init__(iterations, timesteps, logging.ERROR)

        self._scaffold  = scaffold
        self._scaffolds = np.zeros((scaffold_concentration, len(scaffold) - 1), dtype = int)
        self._tileset   = tileset
        self._solution  = np.array(solution, dtype = int)
        self._duration  = duration


    def pre_run(self, data: Dict) -> None:
        data["hi"]    = []
        data["lo"]    = []
        data["temp"]  = np.linspace(80, 20, self._timesteps)
        data["steps"] = np.linspace(0, self._duration, self._timesteps)


    def step(self, iteration: int, timestep: int, data: Dict) -> None:
        s = self._rng.integers(0, self._scaffolds.shape[0]).item()
        p = self._rng.integers(0, self._scaffolds.shape[1]).item()
        t = self._rng.integers(0, len(self._tileset[p])).item()

        # if scaffold is the desired solution
        if (self._scaffolds[s] == self._solution).all():
            return

        # if scaffold position is unoccupied
        if self._scaffolds[s, p] == 0:
            # bind
            self._scaffolds[s, p] = t + 1
        # if the scaffold position is occupied
        else:
            if self._rng.random() < 0.5:
                # replace
                self.__replace(s, p, t)
            else:
                # unbind
                self.__unbind(s, p, 273.15 + data["temp"][timestep])


    def post_step(self, iteration: int, timestep: int, data: Dict) -> None:
        data["hi"].append(1 - (np.count_nonzero(self._scaffolds[:, -2] == 1) / self._scaffolds.shape[0]))
        data["lo"].append(1 - (np.count_nonzero(self._scaffolds[:, -2] == 2) / self._scaffolds.shape[0]))



    def __replace(self, s: int, p: int, t: int) -> None:
        c = self._tileset[p][t]
        b = self._tileset[p][self._scaffolds[s, p] - 1]

        if c == b: return

        m = 0
        n = 0

        if p > 0:
            l = self._tileset[p - 1][self._scaffolds[s, p - 1] - 1]
            m += l[2] != reverse_complement(c[0])
            n += l[2] != reverse_complement(b[0])

        if p < len(self._scaffold) - 2:
            r = self._tileset[p + 1][self._scaffolds[s, p + 1] - 1]
            m += c[2] != reverse_complement(r[0])
            n += b[2] != reverse_complement(r[0])

        if m < n:
            # replace
            self._scaffolds[s, p] = t + 1


    def __unbind(self, s: int, p: int, T: float) -> None:
        b = self._tileset[p][self._scaffolds[s, p] - 1]

        E = energy.delta_G(b[1], self._scaffold[p], T)

        if p > 0:
            l = self._tileset[p - 1][self._scaffolds[s, p - 1] - 1]
            E += 0 if l[2] != reverse_complement(b[0]) else energy.delta_G(l[2], b[0], T)

        if p < len(self._scaffold) - 2:
            r = self._tileset[p + 1][self._scaffolds[s, p + 1] - 1]
            E += 0 if b[2] != reverse_complement(r[0]) else energy.delta_G(b[2], r[0], T)

        if self._rng.random() < np.exp(beta(T) * E):
            # unbind
            self._scaffolds[s, p] = 0




def plot_result(data: Dict[str, List], path:str, name: str, title: str = "Title") -> None:
    Path(f"./output/apps/sdcsim/{path}").mkdir(parents = True, exist_ok = True)

    plt.style.use("ggplot")
    fig, ax1 = plt.subplots(figsize = (8, 5))

    plt.title(title, fontsize = "small")

    ax1.grid(True)
    ax1.set_xlabel("Time (Hours)", fontsize = "small")
    ax1.set_ylabel("Fluoresence",  fontsize = "small")
    ax1.set_ylim(-0.1, 1.1)
    ax1.plot(data["steps"], data["hi"], label = "High", color = "C2")
    ax1.plot(data["steps"], data["lo"], label = "Low",  color = "C3")
    ax1.legend()


    ax2 = ax1.twinx()
    ax2.grid(True)
    ax2.set_ylabel("Temperature", fontsize = "small", color = "C7")
    ax2.tick_params(axis = "y", labelsize = "small", colors = "C7")
    ax2.plot(data["steps"], data["temp"], linestyle = "dashed", color = "C7")

    fig.tight_layout()

    plt.savefig(f"./output/apps/sdcsim/{path}/{name}.png")
    plt.close()
