
import logging

from utils.dna import reverse_complement
from utils.simulations import Simulation, SimulationException

from typing import Callable, Dict, Generator, List, Tuple

from apps.sdcsim.thermodynamics import energy

from apps.sdcsim.domain.scaffold import Scaffold
from apps.sdcsim.domain.tile import Tile

import numpy as np


class SDCSimulation(Simulation):

    def __init__(self):
        super().__init__()


        self._rng = np.random.default_rng()


        self._scaffold = "CGTAACCACCACACCCGCCGCGCT AACCACCACCAGAGCCGCCGCCAG TGAATCGGCCAACGCGCGGGGAGA CTGCGCGTAACCACCACACCCGCC GGGGCGCGAGCTGAAAAGGTGGCA".split(" ")[::-1]
        self._scaffold_concentration = 10
        self._scaffold_positions = 5
        self._scaffolds = np.zeros((self._scaffold_concentration, self._scaffold_positions), dtype = int)


        self._tileset = [
            [("------------", "TGCCACCTTTTCAGCTCGCGCCCC", "GCTGAGAAGAGG", 0)],
            [("CCTCTTCTCAGC", "GGCGGGTGTGGTGGTTACGCGCAG", "GGTCAGGATGAG", 1), ("CATCTCCGATCC", "GGCGGGTGTGGTGGTTACGCGCAG", "GAACGGAGTTGA", 1)],
            [("CTCATCCTGACC", "TCTCCCCGCGCGTTGGCCGATTCA", "GCTGAGAAGAGG", 2), ("TCAACTCCGTTC", "TCTCCCCGCGCGTTGGCCGATTCA", "GGATCGGAGATG", 2)],
            [("CCTCTTCTCAGC", "CTGGCGGCGGCTCTGGTGGTGGTT", "GGTCAGGATGAG", 3), ("CATCTCCGATCC", "CTGGCGGCGGCTCTGGTGGTGGTT", "GAACGGAGTTGA", 3)],
            [("TCAACTCCGTTC", "AGCGCGGCGGGTGTGGTGGTTACG", "------------", 4), ("CTCATCCTGACC", "AGCGCGGCGGGTGTGGTGGTTACG", "GGGTAGTGTGGAGAGGTGGG", 4)]
        ]
        self._tile_concentrations = np.full((self._scaffold_positions, max([len(position) for position in self._tileset])), 30, dtype = int)


        for i in range(self._scaffold_concentration):
            for j in range(self._scaffold_positions):
                self._scaffolds[i, j] = self._rng.integers(1, len(self._tileset[j]) + 1)


        print("\n")
        print(self._scaffolds)
        print("\n")

        print("\n")
        print(self._tile_concentrations)
        print("\n")




    def step(self, iteration: int, timestep: int, data: Dict) -> None:
        self.bind_replace()
        self.bind_unbind()



    def bind_unbind(self) -> None:
        scaffold = self._rng.integers(0, self._scaffolds.shape[0])
        position = self._rng.integers(0, self._scaffolds.shape[1])

        if self._scaffolds[scaffold, position] == 0:
            # bind
            pass
        else:
            # unbind
            # np.random.rand() <
            pass



    def bind_replace(self) -> None:
        # position = np.random.randint(0, len(self._tileset))
        # tile = np.random.randint(0, len(self._tileset[position]))
        pass



    def is_mismatched(self, l: str, r: str) -> bool:
        return l != reverse_complement(r)


    def delta_G_lr(self, l: str, r: str, T: float) -> float:
        r = reverse_complement(r)
        if l != r:
            return 0
        else:
            return energy.delta_G(l, r, T)


    def delta_G_m(self, t: str, s: str, T: float) -> float:
        return energy.delta_G(t, s, T)




def main() -> None:
    SDCSimulation().run(2, 10)


