
from typing import Dict

import numpy as np

import logging


class DiscreteTimeSimulation:

    def __init__(self, logging_level):
        logging.basicConfig()
        self._logger = logging.getLogger(__name__)
        self._logger.setLevel(logging_level)

        self._rng = np.random.default_rng()


    def pre_run(self, iterations: int, timesteps: int, data: Dict) -> None:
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


    def post_run(self, iterations: int, timesteps: int, data: Dict) -> None:
        self._logger.debug(">>> post_run")


    def run(self, iterations: int, timesteps: int, data: Dict = {}) -> Dict:
        self.pre_run(iterations, timesteps, data)
        try:
            for iteration in range(1, iterations + 1):
                self._logger.debug(f">>> iteration {iteration}")
                self.pre_simulate(iteration, data)
                self.__simulate(iteration, timesteps, data)
                self.post_simulate(iteration, data)
        except SimulationException:
            pass
        self.post_run(iterations, timesteps, data)
        return data


    def __simulate(self, iteration: int, timesteps: int, data: Dict) -> None:
        for timestep in range(1, timesteps + 1):
            self._logger.debug(f">>> iteration {iteration} - timestep {timestep}")
            self.pre_step(iteration, timestep, data)
            self.step(iteration, timestep, data)
            self.post_step(iteration, timestep, data)



class SimulationException(Exception):
    pass
