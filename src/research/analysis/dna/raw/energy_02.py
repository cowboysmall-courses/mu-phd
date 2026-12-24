
from utils.nupack import structure_free_energy

from dnalib.utils import reverse_complement
from dnalib.files import read_dna_from_file

from research.analysis.dna import plot_result


def main() -> None:
    size = 24
    sdna = read_dna_from_file("./data/dna/m13_7249_domains.txt").replace(" ", "")[::-1]
    slen = len(sdna)

    t_st = 65

    print("\n")
    print("\tAnalysis - Free Energy - Raw - [3'-5'] - Data 01")
    print("\n")

    print()
    print(f"\t\tNucleotide Count: {slen}")
    print(f"\t\t   Position Size: {size}")
    print("\n")

    sdna += sdna[:size]

    for i in range(size):
        snrg = []
        for j in range(i, slen, size):
            base = sdna[j:j + size]
            if len(base) == size:
                comp = reverse_complement(base)
                snrg.append(structure_free_energy(base, comp, 273.15 + t_st))

        print(f"\tposition {i:>2} completed...", end = "\r")

        plot_result(snrg, "raw", f"m13_7249_[3-5]_data01_{i:02d}_{t_st}", title = "Free Energy - Raw - [3'-5'] - Data 01")

    print("\n\n")
    print("\t  all positions completed.   ")
    print("\n")
