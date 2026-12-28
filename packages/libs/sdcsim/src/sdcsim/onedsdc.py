
from simule import Simulation

from dnalib.utils import reverse_complement
from dnalib.energy import delta_G
from dnalib import beta

from typing import Dict, List, Sequence, Tuple

import numpy as np

import logging


class OneDSDCSimulation(Simulation):

    def __init__(self, scaffold: Tuple[str, int], tileset: List[List[Tuple]], solution: List[int], duration: int = 4):
        super().__init__(logging.ERROR)

        self._scaffold  = scaffold[0].split(" ")[::-1]
        self._scaffolds = np.zeros((scaffold[1], len(scaffold) - 1), dtype = int)
        self._tileset   = tileset
        self._solution  = np.array(solution, dtype = int)
        self._duration  = duration


    def pre_run(self, iterations, timesteps, data: Dict) -> None:
        data["hi"] = []
        data["lo"] = []

        for iteration in range(iterations):
            data["hi"][iteration] = []
            data["lo"][iteration] = []

        data["temp"]  = np.linspace(80, 20, timesteps)
        data["steps"] = np.linspace(0, self._duration, timesteps)


    def post_step(self, iteration: int, timestep: int, data: Dict) -> None:
        data["hi"][iteration].append(1 - (np.count_nonzero(self._scaffolds[:, -2] == 1) / self._scaffolds.shape[0]))
        data["lo"][iteration].append(1 - (np.count_nonzero(self._scaffolds[:, -2] == 2) / self._scaffolds.shape[0]))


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

        E = delta_G(b[1], self._scaffold[p], T)

        if p > 0:
            l = self._tileset[p - 1][self._scaffolds[s, p - 1] - 1]
            E += 0 if l[2] != reverse_complement(b[0]) else delta_G(l[2], b[0], T)

        if p < len(self._scaffold) - 2:
            r = self._tileset[p + 1][self._scaffolds[s, p + 1] - 1]
            E += 0 if b[2] != reverse_complement(r[0]) else delta_G(b[2], r[0], T)

        if self._rng.random() < np.exp(beta(T) * E):
            # unbind
            self._scaffolds[s, p] = 0

