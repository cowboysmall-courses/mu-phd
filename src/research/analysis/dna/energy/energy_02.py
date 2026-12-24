
from utils.nupack import structure_free_energy

from dnalib.utils import reverse_complement
from dnalib.files import read_dna_from_file

from research.analysis.dna import plot_full_results


def main() -> None:
    size = 24
    sdna = read_dna_from_file("./data/dna/m13_7249_domains.txt").replace(" ", "")[::-1]
    slen = len(sdna)

    t_st = 58

    print("\n")
    print("\tAnalysis - Free Energy - Ordered - [3'-5'] - Data 01")
    print("\n")

    print()
    print(f"\t\tNucleotide Count: {slen}")
    print(f"\t\t   Position Size: {size}")
    print("\n")

    sdna += sdna[:size]

    snrg = []
    for i in range(size):
        tnrg = []
        for j in range(i, slen, size):
            base = sdna[j:j + size]
            tnrg.append((structure_free_energy(base, reverse_complement(base), 273.15 + t_st), j, j + size, base))
        data = [x[0] for x in tnrg]

        plot_full_results(data, "The Energy Distribution", "energy/offset", f"m13_7249_[3-5]_data01_{i:02d}_{t_st}", f"Free Energy - [3'-5'] - Data 01 - (Offset {i})")

        print(f"\tposition {i:>2} completed...", end = "\r")

        snrg.extend(tnrg)

    data = [x[0] for x in snrg]

    plot_full_results(data, "The Energy Distribution", "energy/total", f"m13_7249_[3-5]_data01_{t_st}", f"Free Energy - [3'-5'] - Data 01")

    print("\n\n")
    print("\t  all positions completed.   ")
    print("\n")
