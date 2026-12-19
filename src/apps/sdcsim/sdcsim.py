
import logging

from utils.simulations import Simulation, SimulationException

from typing import Callable, Dict, Generator, List, Tuple

from apps.sdcsim.domain.scaffold import Scaffold
from apps.sdcsim.domain.tile import Tile

import numpy as np


class SDCSimulation(Simulation):

    def __init__(self):
        super().__init__()


        self._rng = np.random.default_rng()


        self._scaffold_concentration = 10
        self._scaffold_positions = 5
        self._scaffolds = np.zeros((self._scaffold_concentration, self._scaffold_positions), dtype = int)


        self._tileset = [
            [("TGCCACCTTTTCAGCTCGCGCCCC", "GCTGAGAAGAGG")],
            [("CCTCTTCTCAGC", "GGCGGGTGTGGTGGTTACGCGCAG", "GGTCAGGATGAG"), ("CATCTCCGATCC", "GGCGGGTGTGGTGGTTACGCGCAG", "GAACGGAGTTGA")],
            [("CTCATCCTGACC", "TCTCCCCGCGCGTTGGCCGATTCA", "GCTGAGAAGAGG"), ("TCAACTCCGTTC", "TCTCCCCGCGCGTTGGCCGATTCA", "GGATCGGAGATG")],
            [("CCTCTTCTCAGC", "CTGGCGGCGGCTCTGGTGGTGGTT", "GGTCAGGATGAG"), ("CATCTCCGATCC", "CTGGCGGCGGCTCTGGTGGTGGTT", "GAACGGAGTTGA")],
            [("CTCATCCTGACC", "AGCGCGGCGGGTGTGGTGGTTACG", "GGGTAGTGTGGAGAGGTGGG"), ("TCAACTCCGTTC", "AGCGCGGCGGGTGTGGTGGTTACG")]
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
        # for i in range(self._scaffold_concentration):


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




def main() -> None:
    SDCSimulation().run(2, 10)


