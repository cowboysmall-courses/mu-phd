
from statistics import mean, median, stdev, variance

from utils.analytics import free_energy
from utils.dna import reverse_complement, read_dna_from_file

from seqgen.data import create_filesystem, write_data


def main() -> None:
    size = 24
    sdna = read_dna_from_file("./data/dna/m13_7249_domains.txt").replace(" ", "")
    slen = len(sdna)

    t_st = 65
    sdna += sdna[:size]

    print("\n")
    print("\tSequence Designer - Preprocessing Data")
    print("\n")

    print()
    print(f"\t\tPosition Size: {size:>10}")
    print(f"\t\t  Temperature: {t_st:>10}")
    print(f"\t\t  Nucleotides: {slen:>10}")
    print("\n")


    data = []
    for i in range(slen):
        domain = sdna[i:i + size]

        # (energy, start_position, end_position, temperature, domain)
        data.append((free_energy(domain, reverse_complement(domain), 273.15 + t_st), i, i + size, 273.15 + t_st, domain))

        print(f"\tprocessing position {i + 1:>4}...", end = "\r")

    print("\n\n")
    print("\tprocessing completed.")
    print("\n")

    snrg = [x[0] for x in data]
    print()
    print(f"\t\t  Data Points: {len(snrg):>10}")
    print(f"\t\t         Mean: {mean(snrg):>10.4f}")
    print(f"\t\t       Median: {median(snrg):>10.4f}")
    print(f"\t\t          Min: {min(snrg):>10.4f}")
    print(f"\t\t          Max: {max(snrg):>10.4f}")
    print(f"\t\t      Std Dev: {stdev(snrg):>10.4f}")
    print(f"\t\t     Variance: {variance(snrg):>10.4f}")
    print("\n")

    create_filesystem()
    write_data(sorted(data, key = lambda x: x[0]), "m13_energy")
