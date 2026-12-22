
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

        self._rng = np.random.default_rng()

        self._scaffold = scaffold
        self._scaffold_concentration = scaffold_concentration
        self._scaffold_positions = len(scaffold) - 1
        self._scaffolds = np.zeros((self._scaffold_concentration, self._scaffold_positions), dtype = int)

        self._tileset = tileset

        self._solution = np.array(solution, dtype = int)

        self._duration = duration


    def pre_run(self, data: Dict) -> None:
        data["high"] = []
        data["low"] = []
        data["temp"] = np.linspace(80, 20, self._timesteps)
        data["time"] = np.linspace(0, self._duration, self._timesteps)


    def step(self, iteration: int, timestep: int, data: Dict) -> None:
        T = data["temp"][timestep]

        if self._rng.random() < 0.5:
            self.bind_replace(273.15 + T)
        else:
            self.bind_unbind(273.15 + T)


    def post_step(self, iteration: int, timestep: int, data: Dict) -> None:
        data["high"].append(1 - (np.count_nonzero(self._scaffolds[:, -2] == 1) / self._scaffold_concentration))
        data["low"].append(1 - (np.count_nonzero(self._scaffolds[:, -2] == 2) / self._scaffold_concentration))



    def bind_replace(self, T: float) -> None:
        s, p = self.scaffold_position()

        if (self._scaffolds[s] == self._solution).all():
            return

        i = self.tile_index(p)

        if self._scaffolds[s, p] == 0:
            # bind
            self._scaffolds[s, p] = i + 1
        else:
            t = self._tileset[p][i]
            u = self._tileset[p][self._scaffolds[s, p] - 1]

            if t != u:
                m = 0
                n = 0

                if p > 0:
                    l = self._tileset[p - 1][self._scaffolds[s, p - 1] - 1]
                    m += 1 if self.is_mismatched(l[2], t[0]) else 0
                    n += 1 if self.is_mismatched(l[2], u[0]) else 0

                if p < self._scaffold_positions - 1:
                    r = self._tileset[p + 1][self._scaffolds[s, p + 1] - 1]
                    m += 1 if self.is_mismatched(t[2], r[0]) else 0
                    n += 1 if self.is_mismatched(u[2], r[0]) else 0

                if m < n:
                    # replace
                    self._scaffolds[s, p] = i + 1



    def bind_unbind(self, T: float) -> None:
        s, p = self.scaffold_position()

        if (self._scaffolds[s] == self._solution).all():
            return

        if self._scaffolds[s, p] == 0:
            # bind
            self._scaffolds[s, p] = self.tile_index(p) + 1
        else:
            t = self._tileset[p][self._scaffolds[s, p] - 1]

            E = self.delta_G_m(t[1], self._scaffold[p], T)

            if p > 0:
                l = self._tileset[p - 1][self._scaffolds[s, p - 1] - 1]
                E += self.delta_G_lr(l[2], t[0], T)

            if p < self._scaffold_positions - 1:
                r = self._tileset[p + 1][self._scaffolds[s, p + 1] - 1]
                E += self.delta_G_lr(t[2], r[0], T)

            if self._rng.random() < np.exp(beta(T) * E):
                # unbind
                self._scaffolds[s, p] = 0



    def scaffold_position(self) -> Tuple[int, int]:
        scaffold = self._rng.integers(0, self._scaffolds.shape[0]).item()
        position = self._rng.integers(0, self._scaffolds.shape[1]).item()
        return (scaffold, position)

    def tile_index(self, position: int) -> int:
        return self._rng.integers(0, len(self._tileset[position])).item()



    def is_mismatched(self, l: str, r: str) -> bool:
        return l != reverse_complement(r)


    def delta_G_m(self, t: str, s: str, T: float) -> float:
        return energy.delta_G(t, s, T)


    def delta_G_lr(self, l: str, r: str, T: float) -> float:
        if self.is_mismatched(l, r):
            return 0
        else:
            return energy.delta_G(l, r, T)




def plot_result(high: List[float], low: List[float], temperature: list[float], timesteps: list[float], path:str, name: str, title: str = "Title") -> None:
    Path(f"./output/apps/sdcsim/{path}").mkdir(parents = True, exist_ok = True)

    plt.style.use("ggplot")
    fig, ax1 = plt.subplots(figsize = (8, 5))

    plt.title(title, fontsize = "small")

    ax1.grid(True)
    ax1.set_xlabel("Time (Hours)", fontsize = "small")
    ax1.set_ylabel("Fluoresence", fontsize = "small")
    ax1.set_ylim(-0.1, 1.1)
    ax1.plot(timesteps, high, label = "High", color = "C2")
    ax1.plot(timesteps, low, label = "Low", color = "C3")
    ax1.legend()


    ax2 = ax1.twinx()
    ax2.grid(True)
    ax2.set_ylabel("Temperature", fontsize = "small", color = "C7")
    ax2.tick_params(axis = "y", labelsize = "small", colors = "C7")
    ax2.plot(timesteps, temperature, linestyle = "dashed", color = "C7")

    fig.tight_layout()

    plt.savefig(f"./output/apps/sdcsim/{path}/{name}.png")
    plt.close()
