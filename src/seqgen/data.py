
import csv

from pathlib import Path

from typing import List, Tuple



def write_data(data: List[Tuple], filename: str, path: str = "./data/seqgen") -> None:
    Path(path).mkdir(parents = True, exist_ok = True)

    with open(f"{path}/{filename}.csv", "w") as f:
        writer = csv.writer(f)
        writer.writerows(data)


def read_data(filename: str, path: str = "./data/seqgen") -> List[Tuple]:
    rows = []

    with open(f"{path}/{filename}.csv", "r") as f:
        reader = csv.reader(f)
        for row in reader:
            rows.append((float(row[0]), int(row[1]), int(row[2]), float(row[3]), row[4]))

    return rows
