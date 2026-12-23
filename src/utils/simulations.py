
from typing import Dict

import numpy as np

import logging


class Simulation:

    def __init__(self, iterations: int, timesteps: int, logging_level):
        self._rng = np.random.default_rng()

        self._iterations = iterations
        self._timesteps  = timesteps

        logging.basicConfig()
        self._logger = logging.getLogger(__name__)
        self._logger.setLevel(logging_level)


    def pre_run(self, data: Dict) -> None:
        self._logger.debug(">>> pre_run")


    def pre_simulate(self, iteration: int, data: Dict) -> None:
        self._logger.debug(">>> pre_simulate")


    def pre_step(self, iteration: int, timestep: int, data: Dict) -> None:
        self._logger.debug(">>> pre_step")


    def step(self, iteration: int, timestep: int, data: Dict) -> None:
        pass


    def post_step(self, iteration: int, timestep: int, data: Dict) -> None:
        self._logger.debug(">>> post_step")


    def post_simulate(self, iteration: int, data: Dict) -> None:
        self._logger.debug(">>> post_simulate")


    def post_run(self, data: Dict) -> None:
        self._logger.debug(">>> post_run")


    def run(self, data: Dict = {}) -> Dict:
        self.pre_run(data)
        try:
            for iteration in range(self._iterations):
                self._logger.debug(f">>> iteration {iteration + 1}")
                self.pre_simulate(iteration, data)
                self.__simulate(iteration, data)
                self.post_simulate(iteration, data)
        except SimulationException:
            pass
        self.post_run(data)
        return data


    def __simulate(self, iteration: int, data: Dict) -> None:
        for timestep in range(self._timesteps):
            self._logger.debug(f">>> iteration {iteration + 1} - timestep {timestep + 1}")
            self.pre_step(iteration, timestep, data)
            self.step(iteration, timestep, data)
            self.post_step(iteration, timestep, data)



class SimulationException(Exception):
    pass


