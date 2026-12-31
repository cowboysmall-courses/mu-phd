
from typing import Any, List, Tuple

from dnalib import beta, k_f, N_A, u_0
from dnalib.utils import reverse_complement
from dnalib.energy import delta_G


from numpy.typing import NDArray

import numpy as np


"""

    forward:
        - bind
        - replace

    backward:
        - unbind



"""


# def calculate_pos()


# def calculate_lr()


def delta_G_pos(scaf: List[str], scafs: NDArray, tiles: List[List[Tuple]], T: float) -> NDArray:
    E = np.zeros(scafs.shape, dtype = float)

    for i in range(scafs.shape[0]):
        for j in range(scafs.shape[1]):
            if scafs[i, j] != 0:
                E[i, j] = delta_G(scaf[j], tiles[j][scafs[i, j] - 1][1], T)

    return E


def delta_G_lr(scafs: NDArray, tiles: List[List[Tuple]], T: float) -> NDArray:
    E = np.zeros((scafs.shape[0], scafs.shape[1] + 1), dtype = float)

    for i in range(scafs.shape[0]):
        for j in range(1, scafs.shape[1]):
            if scafs[i, j - 1] != 0 and scafs[i, j] != 0:
                E[i, j] = delta_G(tiles[j - 1][scafs[i, j - 1] - 1][2], tiles[j][scafs[i, j] - 1][0], T)

    return E[:, 1:] + E[:, :-1]


def rate_attach(C: NDArray) -> NDArray:
    return k_f * C


def rate_detach(dG_pos: NDArray, dG_lr: NDArray, T: float) -> NDArray:
    return k_f * u_0 * np.exp(beta(T) * (dG_pos + dG_lr))


def find_tile_reaction(rate, U) -> Tuple[int, int]:
    S = 0

    for i in range(rate.shape[0]):
        for j in range(rate.shape[1]):
            S += rate[i, j]
            if S > U:
                return (i, j)

    return rate.shape


def find_scaffold_reaction(rate, U) -> Tuple[int, int]:
    S = 0

    for i in range(rate.shape[0]):
        for j in range(rate.shape[1]):
            S += rate[i, j]
            if S > U:
                return (i, j)

    return rate.shape



def main() -> None:
    scaf  = ["CGTAACCACCACACCCGCCGCGCT", "AACCACCACCAGAGCCGCCGCCAG", "TGAATCGGCCAACGCGCGGGGAGA", "CTGCGCGTAACCACCACACCCGCC", "GGGGCGCGAGCTGAAAAGGTGGCA"][::-1]
    conc  = 1000
    # conc  = 10

    tiles = [
        [("------------", "TGCCACCTTTTCAGCTCGCGCCCC", "GGCTTGGAAAGA", 0, 20000)],
        [("CCTCTTCTCAGC", "GGCGGGTGTGGTGGTTACGCGCAG", "GGTCAGGATGAG", 1, 20000), ("TCTTTCCAAGCC", "GGCGGGTGTGGTGGTTACGCGCAG", "AATGGTGGCATT", 1, 20000)],
        [("CTCATCCTGACC", "TCTCCCCGCGCGTTGGCCGATTCA", "GCTGAGAAGAGG", 2, 20000), ("AATGCCACCATT", "TCTCCCCGCGCGTTGGCCGATTCA", "GGCTTGGAAAGA", 2, 20000)],
        [("CCTCTTCTCAGC", "CTGGCGGCGGCTCTGGTGGTGGTT", "GGGTAGTGTGGAGAGGTGGG", 3, 20000), ("TCTTTCCAAGCC", "CTGGCGGCGGCTCTGGTGGTGGTT", "------------", 3, 20000)]
    ]

    # scafs = np.zeros((conc, len(scaf) - 1), dtype = int)
    scafs = np.ones((conc, len(scaf) - 1), dtype = int)

    tconc = np.full((4, 2), 10000, dtype = int)
    tconc[0, 1] = 0

    # T = np.linspace()
    T = 273.15 + 80
    t = 0
    u = 0

    for _ in range(10):

        dG_pos = delta_G_pos(scaf, scafs, tiles, T)
        dG_lr  = delta_G_lr(scafs, tiles, T)

        rate_a = rate_attach(tconc)
        rate_d = rate_detach(dG_pos, dG_lr, T)

        prop_1 = np.sum(np.sum(rate_a, axis = 1), axis = 0)
        prop_2 = np.sum(np.sum(rate_d, axis = 1), axis = 0)
        prop_t = prop_1 + prop_2

        print()
        print(prop_1)
        print()
        print(prop_2)
        print()

        r  = np.random.uniform(0, 1, 2)

        t += -np.log(r[0]) / prop_t
        u += np.random.exponential(1 / prop_t)

        S = 0
        U = prop_t * r[1]
        if U < prop_1:
            t_loc = find_tile_reaction(rate_a, U)
            # print(f"    tile location: {t_loc}")
        else:
            s_loc = find_scaffold_reaction(rate_d, U - prop_1)
            # print(f"scaffold location: {s_loc}")

    print()
    print(f"Time Elapsed: t = {t}, u = {u}")
    print()
    # print(rate_a)
    # print()
    # print(rate_d)
    # print()
    # print(r)
    # print()
    # print(dT)





    # scafs[2, 0] = 1
    # scafs[2, 1] = 2
    # scafs[2, 2] = 2
    # scafs[2, 3] = 2

    # scafs[5, 1] = 2
    # scafs[5, 2] = 2

    # scafs[7, 2] = 2
    # scafs[7, 3] = 2

    # dG_mp = np.zeros((conc, len(scaf) - 1), dtype = int)
    # dG_lr = np.zeros((conc, len(scaf) - 2), dtype = int)

    # print()
    # print(delta_G_mp(scaf, scafs, tiles, 273.15))
    # print()

    # print()
    # print(delta_G_mp(scaf, scafs, tiles, 273.15))
    # print()

    # print()
    # print(delta_G_lr(scafs, tiles, 273.15))
    # print()


    # print(delta_G("GGGGCGCGAGCTGAAAAGGTGGCA", "TGCCACCTTTTCAGCTCGCGCCCC", 273.15))
    # print(delta_G("CTGCGCGTAACCACCACACCCGCC", "GGCGGGTGTGGTGGTTACGCGCAG", 273.15))
    # print(delta_G("TGAATCGGCCAACGCGCGGGGAGA", "TCTCCCCGCGCGTTGGCCGATTCA", 273.15))
    # print(delta_G("AACCACCACCAGAGCCGCCGCCAG", "CTGGCGGCGGCTCTGGTGGTGGTT", 273.15))


    # print(delta_G("GGCTTGGAAAGA", "TCTTTCCAAGCC", 273.15))
    # print(delta_G("AATGGTGGCATT", "AATGCCACCATT", 273.15))
    # print(delta_G("GGCTTGGAAAGA", "TCTTTCCAAGCC", 273.15))

