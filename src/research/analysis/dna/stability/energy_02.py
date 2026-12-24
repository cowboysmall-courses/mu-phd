
from utils.nupack import ensemble_free_energy, minimum_free_energy

from dnalib.files import read_dna_from_file

from research.analysis.dna import plot_result


def main() -> None:
    size = 624
    sdna = read_dna_from_file("./data/dna/m13_7249_domains.txt").replace(" ", "")[::-1]
    slen = len(sdna)

    t_st = 65

    print("\n")
    print("\tAnalysis - Free Energy - Stability - [3'-5'] - Data 01")
    print("\n")

    print()
    print(f"\t\tNucleotide Count: {slen}")
    print(f"\t\t   Position Size: {size}")
    print("\n")

    sdna += sdna[:size]

    snrg = []
    for i in range(slen):
        base = sdna[i:i + size]
        G_MFE = minimum_free_energy([base], 273.15 + t_st)
        G_EFE = ensemble_free_energy([base], 273.15 + t_st)
        snrg.append(G_MFE - G_EFE)
        if (i + 1) % 10 == 0:
            print(f"\t{i + 1:>5} positions calculated...", end = "\r")

    plot_result(snrg, "stability", f"m13_7249_[3-5]_data01_{t_st}", title = "Free Energy - Stability - [3'-5'] - Data 01")

    print("\n\n")
    print("\t  all positions calculated.   ")
    print("\n")
