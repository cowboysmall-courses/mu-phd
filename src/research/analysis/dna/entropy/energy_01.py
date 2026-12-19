
from utils.nupack import ensemble_free_energy, minimum_free_energy
from utils.dna import read_dna_from_file
from research.analysis.dna import plot_xy

import numpy as np


def main() -> None:
    size = 624
    sdna = read_dna_from_file("./data/dna/m13_7249_domains.txt").replace(" ", "")
    slen = len(sdna)

    print("\n")
    print("\tAnalysis - Free Energy - Entropy - [5'-3'] - Data 01")
    print("\n")

    print()
    print(f"\t\tNucleotide Count: {slen}")
    print(f"\t\t   Position Size: {size}")
    print("\n")

    TS = 1000

    F0 = np.linspace(35, 65, num = TS)
    FT = np.zeros(TS)
    DT = 30 / TS

    DE = []
    for T in range(TS):
        FT[T] = ensemble_free_energy([sdna[:size]], 273.15 + F0[T])
        if (T + 1) % 10 == 0:
            print(f"\t{T + 1:>5} calculations completed...", end = "\r")

    plot_xy(F0[1:].tolist(), ((FT[1:] - FT[:-1]) / DT).tolist(), "entropy", "analysis_01", "Entropy : $\\Delta_{T} (F)$", "T", "S")

    print("\n\n")
    print("\t  all calculations completed.   ")
    print("\n")
