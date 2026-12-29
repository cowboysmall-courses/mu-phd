
from sdcsim.temperature import Protocol, Stage

import math


def test_stage():
    stage = Stage(80, 20, 100, 4)

    assert len(stage.get_temperatures()) == 100


def test_stage_temperature():
    stage = Stage(80, 20, 100, 4)

    assert math.isclose(stage.get_temperature(0),  80, abs_tol = 0.5)
    assert math.isclose(stage.get_temperature(49), 50, abs_tol = 0.5)
    assert math.isclose(stage.get_temperature(99), 20, abs_tol = 0.5)


def test_protocol():
    stages = [
        Stage(80, 80, 50,  1),
        Stage(80, 20, 850, 3),
        Stage(20, 20, 100, 1)
    ]

    protocol = Protocol(stages)

    assert len(protocol.get_temperatures()) == 1000
    assert len(protocol.get_times())        == 1000


def test_protocol_temperature():
    stages = [
        Stage(80, 80, 50,  1),
        Stage(80, 20, 850, 3),
        Stage(20, 20, 100, 1)
    ]

    protocol = Protocol(stages)

    assert math.isclose(protocol.get_temperature(0)   , 80, abs_tol = 0.5)
    assert math.isclose(protocol.get_temperature(49)  , 80, abs_tol = 0.5)
    assert math.isclose(protocol.get_temperature(50)  , 80, abs_tol = 0.5)
    assert math.isclose(protocol.get_temperature(192) , 70, abs_tol = 0.5)
    assert math.isclose(protocol.get_temperature(333) , 60, abs_tol = 0.5)
    assert math.isclose(protocol.get_temperature(475) , 50, abs_tol = 0.5)
    assert math.isclose(protocol.get_temperature(617) , 40, abs_tol = 0.5)
    assert math.isclose(protocol.get_temperature(758) , 30, abs_tol = 0.5)
    assert math.isclose(protocol.get_temperature(899) , 20, abs_tol = 0.5)
    assert math.isclose(protocol.get_temperature(900) , 20, abs_tol = 0.5)
    assert math.isclose(protocol.get_temperature(999) , 20, abs_tol = 0.5)
