

from nupack import Model, structure_energy, pfunc, mfe

from typing import List


def structure_free_energy(S1: str, S2: str, T: float) -> float:
    model = Model(material = "dna", kelvin = T)
    strct = "+".join(["("*len(S1), ")"*len(S2)])
    return structure_energy([S1, S2], strct, model)

def binding_free_energy(S1: str, S2: str, T: float) -> float:
    model = Model(material = "dna", kelvin = T)
    return pfunc([S1, S2], model)[0] - pfunc([S1], model)[0] - pfunc([S2], model)[0]

def minimum_free_energy(strands: List[str], T: float) -> float:
    model = Model(material = "dna", kelvin = T)
    return mfe(strands, model)[0].energy

def partition_function(strands: List[str], T: float) -> float:
    model = Model(material = "dna", kelvin = T)
    return pfunc(strands, model)[0]

def ensemble_free_energy(strands: List[str], T: float) -> float:
    model = Model(material = "dna", kelvin = T)
    return pfunc(strands, model)[1]
