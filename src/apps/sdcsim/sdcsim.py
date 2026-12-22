
from utils.dna import reverse_complement
from utils.simulations import Simulation

from pathlib import Path
from typing import Dict, List, Tuple

from apps.sdcsim.thermodynamics import energy, beta, k_f, u_0

import matplotlib.pyplot as plt
import numpy as np

import logging


class SDCSimulation(Simulation):

    def __init__(self, iterations: int, timesteps: int):
        super().__init__(iterations, timesteps, logging.ERROR)

        self._rng = np.random.default_rng()

        self._timesteps = timesteps

        self._scaffold = "CGTAACCACCACACCCGCCGCGCT AACCACCACCAGAGCCGCCGCCAG TGAATCGGCCAACGCGCGGGGAGA CTGCGCGTAACCACCACACCCGCC GGGGCGCGAGCTGAAAAGGTGGCA".split(" ")[::-1]
        self._scaffold_concentration = 5000
        self._scaffold_positions = 5
        self._scaffolds = np.zeros((self._scaffold_concentration, self._scaffold_positions), dtype = int)

        self._tileset = [
            [("------------", "TGCCACCTTTTCAGCTCGCGCCCC", "GCTGAGAAGAGG", 0)],
            [("CCTCTTCTCAGC", "GGCGGGTGTGGTGGTTACGCGCAG", "GGTCAGGATGAG", 1), ("CATCTCCGATCC", "GGCGGGTGTGGTGGTTACGCGCAG", "GAACGGAGTTGA", 1)],
            [("CTCATCCTGACC", "TCTCCCCGCGCGTTGGCCGATTCA", "GCTGAGAAGAGG", 2), ("TCAACTCCGTTC", "TCTCCCCGCGCGTTGGCCGATTCA", "GGATCGGAGATG", 2)],
            [("CCTCTTCTCAGC", "CTGGCGGCGGCTCTGGTGGTGGTT", "GGTCAGGATGAG", 3), ("CATCTCCGATCC", "CTGGCGGCGGCTCTGGTGGTGGTT", "GAACGGAGTTGA", 3)],
            [("CTCATCCTGACC", "AGCGCGGCGGGTGTGGTGGTTACG", "GGGTAGTGTGGAGAGGTGGG", 4), ("TCAACTCCGTTC", "AGCGCGGCGGGTGTGGTGGTTACG", "------------", 4)]
        ]
        self._tile_concentrations = np.full((self._scaffold_positions, max([len(position) for position in self._tileset])), 3000, dtype = int)

        self._solution  = np.full(self._scaffold_positions, 1, dtype = int)



    def pre_run(self, data: Dict) -> None:
        data["fluoresence"] = []
        data["temperatures"] = np.linspace(80, 20, self._timesteps)


    def step(self, iteration: int, timestep: int, data: Dict) -> None:
        T = data["temperatures"][timestep]

        if  self._rng.random() < 0.5:
            self.bind_replace(273.15 + T)
        else:
            self.bind_unbind(273.15 + T)


    def post_step(self, iteration: int, timestep: int, data: Dict) -> None:
        data["fluoresence"].append(1 - (np.count_nonzero(self._scaffolds[:, -1] == 2) / self._scaffold_concentration))


    # def post_run(self, data: Dict) -> None:
    #     print("\n")
    #     print(self._scaffolds)
    #     print("\n")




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

                if m <= n:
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







def main() -> None:
    data = SDCSimulation(1, 3000000).run()
    plot_result(data["fluoresence"], data["temperatures"], list(range(3000000)), "basic", "simulation_01", "Results")



def plot_result(fluoresence: List[float], temperature: list[float], timesteps: list[int], path:str, name: str, title: str = "Title") -> None:
    Path(f"./output/apps/sdcsim/{path}").mkdir(parents = True, exist_ok = True)

    plt.style.use("ggplot")
    fig, ax1 = plt.subplots(figsize = (8, 5))

    plt.title(title)

    ax1.grid(True)
    ax1.set_xlabel("Timestep")
    ax1.set_ylabel("Fluoresence")
    ax1.set_ylim(0, 1.2)
    ax1.plot(timesteps, fluoresence, color = "C2")


    ax2 = ax1.twinx()
    ax2.grid(True)
    ax2.set_ylabel("Temperature")
    ax2.plot(timesteps, temperature, color = "red", linestyle = "dashed")

    fig.tight_layout()

    plt.savefig(f"./output/apps/sdcsim/{path}/{name}.png")
    plt.close()


