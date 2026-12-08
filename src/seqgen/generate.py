
from typing import Dict, List, Set, Tuple

from seqgen import read_data, write_compute, Type
from utils.dna import reverse_complements

import bisect


NULL_COMPUTE = "____________"
FLUO_COMPUTE = "TTGGGATGCGAAGGGATGGT"
QUEN_COMPUTE = "GGGTAGTGTGGAGAGGTGGG"


def main() -> None:
    print("\n")
    print("\t\tSequence Designer - Generating a Compute (Scaffold and Tiles)\n\n")



    print("\t\tGenerating Scaffold:\n")

    s_data = read_data("scaffold_domains_m13")
    s_size = 5
    e_strt = -25.00
    e_step = 0.25

    s_dmns = create_scaffold(s_data, s_size, e_strt, e_step)

    print("\n".join([f"\t\t\t{domain}" for domain in s_dmns]))
    print("\n")

    print("\t\tGenerating Scaffold Complete.\n\n")



    print("\t\tGenerating Tiles:\n")

    t_dmns = reverse_complements(s_dmns[::-1])
    e_data = read_data("compute_domains_00", type = Type.COMPUTE)
    o_data = read_data("compute_domains_01", type = Type.COMPUTE)
    c_size = 8

    c_tles = create_tiles(s_size, c_size, t_dmns, e_data, o_data)

    for c_tile in c_tles:
        print(f"\t\t{c_tile}")
        # print("\n".join([f"\t\t\t{tile[0]} {tile[1]} {tile[2]}" for tile in c_tles[c_tile]]))
        print("\n".join([f"\t\t\t{tile}" for tile in c_tles[c_tile]]))
        print("\n")

    # print("\n".join([f"\t\t\t{tile[0]} {tile[1]} {tile[2]}" for tile in c_tles]))
    # print("\n")

    print("\t\tGenerating Tiles Complete.\n\n")



    print("\t\tWriting Compute:\n")

    write_compute({"scaffold": " ".join(s_dmns), "tiles": c_tles}, "compute")
    # write_compute({"scaffold": " ".join(s_dmns), "tiles": [" ".join(t) for t in c_tles]}, "compute")

    print("\t\tCompute Successfully Written.\n\n")




def check_constraints(row: Tuple, selected: Set) -> bool:
    return row[4] not in selected



def create_scaffold(s_data: List[Tuple], s_size: int, e_strt: float, e_step: float) -> List[str]:
    s_dmns = []

    d_slct = set()
    while len(s_dmns) < s_size:
        i = bisect.bisect_right(s_data, e_strt, key = lambda x: x[0])

        while True:
            if check_constraints(s_data[i], d_slct):
                domain = s_data[i][4]
                s_dmns.append(domain)
                # s_dmns.append(f"{chr(65 + s_size - len(s_dmns))} {domain}")
                d_slct.add(domain)
                break
            else:
                i += 1

        e_strt += e_step

    return s_dmns



def create_tiles(s_size: int, c_size: int, t_dmns: List[str], e_data: List[Tuple], o_data: List[Tuple]) -> Dict[str, List[Tuple]]:
    c_tiles = []
    c_data  = [e_data, o_data]

    c_dict = {}

    c_dict[t_dmns[0]] = []
    for c in c_data[0][:c_size]:
        # c_tiles.append((NULL_COMPUTE, t_dmns[0], c[0]))
        # c_dict[t_dmns[0]].append((NULL_COMPUTE, t_dmns[0], c[0]))
        c_dict[t_dmns[0]].append(f"{NULL_COMPUTE} {t_dmns[0]} {c[0]}")

    # for i in range(1, s_size - 1):
    #     for c1, c2 in zip(c_data[((i - 1) % 2)][:c_size], c_data[(i % 2)][:c_size]):
    #         c_tiles.append((c1[1], t_dmns[i], c2[0]))

    for i in range(1, s_size - 1):
        c_dict[t_dmns[i]] = []
        for c1 in c_data[((i - 1) % 2)][:c_size]:
            for c2 in c_data[(i % 2)][:c_size]:
                # c_tiles.append((c1[1], t_dmns[i], c2[0]))
                # c_dict[t_dmns[i]].append((c1[1], t_dmns[i], c2[0]))
                c_dict[t_dmns[i]].append(f"{c1[1]} {t_dmns[i]} {c2[0]}")

    c_dict[t_dmns[-1]] = []
    for c in c_data[(s_size % 2)][:c_size]:
        # c_tiles.append((c[1], t_dmns[-1], NULL_COMPUTE))
        # c_tiles.append((c[1], t_dmns[-1], QUEN_COMPUTE))
        # c_dict[t_dmns[-1]].append((c[1], t_dmns[-1], NULL_COMPUTE))
        # c_dict[t_dmns[-1]].append((c[1], t_dmns[-1], QUEN_COMPUTE))
        c_dict[t_dmns[-1]].append(f"{c[1]} {t_dmns[-1]} {NULL_COMPUTE}")
        c_dict[t_dmns[-1]].append(f"{c[1]} {t_dmns[-1]} {QUEN_COMPUTE}")

    # return c_tiles
    return c_dict
