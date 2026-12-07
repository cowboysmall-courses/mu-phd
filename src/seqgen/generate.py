
from typing import Set, Tuple

from seqgen.data import read_data, write_compute, Type
from utils.dna import reverse_complements

import bisect


def check_constraints(row: Tuple, selected: Set) -> bool:
    return row[4] not in selected


def main() -> None:
    s_data  = read_data("scaffold_domains_m13")
    c_data  = [

        read_data("compute_domains_00", type = Type.COMPUTE),
        read_data("compute_domains_01", type = Type.COMPUTE)
    ]

    e_start = -25.00
    e_step  =   0.25

    s_size  = 5
    c_size  = 2

    slctd   = set()
    dmns    = []



    print("\n")
    print("\tSequence Designer - Generating a Scaffold")
    print("\n")



    while len(dmns) < s_size:
        i = bisect.bisect_right(s_data, e_start, key = lambda x: x[0])

        while True:
            if check_constraints(s_data[i], slctd):
                dmns.append(s_data[i][4])
                slctd.add(s_data[i][4])
                break
            else:
                i += 1

        e_start += e_step


    s_dmns  = reverse_complements(dmns[::-1])

    print("\t\tScaffold Domains:\n")
    print(f"\t\t{"\n\t\t".join(s_dmns)}")
    print("\n")



    print("\t\tTile Domains:\n")

    c_tiles = []

    for c in c_data[0][:c_size]:
        tile = f"____________ {dmns[0]} {c[0]}"
        c_tiles.append(tile)
        print(f"\t\t{tile}")

    print()

    for i in range(1, s_size - 1):
        for c1 in c_data[((i - 1) % 2)][:c_size]:
            for c2 in c_data[(i % 2)][:c_size]:
                tile = f"{c1[1]} {dmns[i]} {c2[0]}"
                c_tiles.append(tile)
                print(f"\t\t{tile}")
        print()

    for c in c_data[(len(dmns) % 2)][:c_size]:
        # Fluorophore-labelled strands
        fluoro = f"{c[1]} {dmns[-1]} TTGGGATGCGAAGGGATGGT"
        c_tiles.append(fluoro)
        print(f"\t\t{fluoro}")

        # Quencher-labelled strands
        quench = f"{c[1]} {dmns[-1]} GGGTAGTGTGGAGAGGTGGG"
        c_tiles.append(quench)
        print(f"\t\t{quench}")

    print("\n")


    write_compute({"scaffold": " ".join(s_dmns), "tiles": c_tiles}, "compute")

    print("\t\tCompute Successfully Written\n")
    print("\n")

