
import logging

from utils.simulations import Simulation, SimulationException

from typing import Callable, Dict, Generator, List, Tuple

from sdc.domain.scaffold import Scaffold
from sdc.domain.tile import Tile

import numpy as np


class SDCSimulation(Simulation):

    def __init__(self):
        super().__init__()
        self._scaffold_concentration = 10
        self._scaffold_positions = 5
        self._tileset = [
            [("TGCCACCTTTTCAGCTCGCGCCCC", "GCTGAGAAGAGG")],
            [("CCTCTTCTCAGC", "GGCGGGTGTGGTGGTTACGCGCAG", "GGTCAGGATGAG"), ("CATCTCCGATCC", "GGCGGGTGTGGTGGTTACGCGCAG", "GAACGGAGTTGA")],
            [("CTCATCCTGACC", "TCTCCCCGCGCGTTGGCCGATTCA", "GCTGAGAAGAGG"), ("TCAACTCCGTTC", "TCTCCCCGCGCGTTGGCCGATTCA", "GGATCGGAGATG")],
            [("CCTCTTCTCAGC", "CTGGCGGCGGCTCTGGTGGTGGTT", "GGTCAGGATGAG"), ("CATCTCCGATCC", "CTGGCGGCGGCTCTGGTGGTGGTT", "GAACGGAGTTGA")],
            [("CTCATCCTGACC", "AGCGCGGCGGGTGTGGTGGTTACG", "GGGTAGTGTGGAGAGGTGGG"), ("TCAACTCCGTTC", "AGCGCGGCGGGTGTGGTGGTTACG")]
        ]
        self._scaffolds = np.zeros((self._scaffold_concentration, self._scaffold_positions), dtype = int)

        self._rng = np.random.default_rng()

        for i in range(self._scaffold_concentration):
            for j in range(self._scaffold_positions):
                self._scaffolds[i, j] = self._rng.integers(1, len(self._tileset[j]) + 1)

        print(self._scaffolds)


    def step(self, iteration: int, timestep: int, data: Dict) -> None:
        pass



def main() -> None:
    SDCSimulation().run(2, 10)


