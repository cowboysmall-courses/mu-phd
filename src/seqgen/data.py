
from typing import Dict, List, Tuple

from enum import auto, StrEnum
from pathlib import Path

import json
import csv


class Type(StrEnum):
    SCAFFOLD = auto()
    COMPUTE  = auto()
    OUTPUT   = auto()
    UNKNOWN  = auto()


def create_filesystem(path: str = "./data/seqgen") -> None:
    Path(path).mkdir(parents = True, exist_ok = True)


def write_compute(compute: Dict, filename: str, type: Type = Type.OUTPUT, path: str = "./data/seqgen") -> None:
    Path(f"{path}/{str(type)}").mkdir(parents = True, exist_ok = True)

    with open(f"{path}/{str(type)}/{filename}.json", "w") as f:
        json.dump(compute, f, indent = 4)


def write_data(data: List[Tuple], filename: str, type: Type = Type.SCAFFOLD, path: str = "./data/seqgen") -> None:
    Path(f"{path}/{str(type)}").mkdir(parents = True, exist_ok = True)

    with open(f"{path}/{str(type)}/{filename}.csv", "w") as f:
        writer = csv.writer(f)
        writer.writerows(data)


def read_data(filename: str, type: Type = Type.SCAFFOLD, path: str = "./data/seqgen") -> List[Tuple]:
    rows = []

    with open(f"{path}/{str(type)}/{filename}.csv", "r") as f:
        reader = csv.reader(f)
        for row in reader:
            if type == Type.SCAFFOLD:
                rows.append((float(row[0]), int(row[1]), int(row[2]), float(row[3]), row[4]))
            elif type == Type.COMPUTE:
                rows.append((row[0], row[1]))
            else: # UNKNOWN
                rows.append(row)

    return rows
