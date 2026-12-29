
from typing import List

import numpy as np


class Protocol:

    def __init__(self, stages: List[Stage]):
        self._stages   = stages
        self._temps    = []

        self._duration = 0
        self._steps    = 0

        for stage in stages:
            self._temps.extend(stage.get_temperatures())
            self._duration += stage.get_duration()
            self._steps    += stage.get_steps()

        self._times = np.linspace(0, self._duration, self._steps).tolist()


    def get_temperature(self, step: int) -> float:
        return self._temps[step]


    def get_temperatures(self) -> List[float]:
        return self._temps


    def get_duration(self) -> float:
        return self._duration


    def get_steps(self) -> int:
        return self._steps


    def get_times(self) -> List[float]:
        return self._times


class Stage:

    def __init__(self, T1: float, T2: float, steps: int, duration: float):
        self._steps    = steps
        self._duration = duration

        self._temps    = np.linspace(T1, T2, steps)


    def get_temperature(self, timestep: int) -> float:
        return self._temps[timestep]


    def get_temperatures(self) -> List[float]:
        return self._temps.tolist()


    def get_steps(self) -> int:
        return self._steps


    def get_duration(self) -> float:
        return self._duration
