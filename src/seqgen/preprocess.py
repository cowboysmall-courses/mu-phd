
from statistics import mean, median, stdev, variance

from utils.analytics import free_energy
from utils.dna import reverse_complement, read_dna_from_file

from seqgen import create_filesystem, write_data


def main() -> None:
    print("\n")
    print("\t\tSequence Designer - Data Preprocessing\n\n")



    print("\t\tPreprocessing Data:\n")

    sdna = read_dna_from_file("./data/dna/m13_7249_domains.txt").replace(" ", "")
    slen = len(sdna)
    size = 24

    temp = 65
    sdna += sdna[:size]

    print(f"\t\t\t  Nucleotides: {slen:>10}")
    print(f"\t\t\tPosition Size: {size:>10}")
    print(f"\t\t\t  Temperature: {temp:>10}")
    print()

    data = []

    for i in range(slen):
        domain = sdna[i:i + size]
        # (energy, start_position, end_position, temperature, domain)
        data.append((free_energy(domain, reverse_complement(domain), 273.15 + temp), i, i + size, 273.15 + temp, domain))
        print(f"\t\t\t     Position: {i + 1:>10}", end = "\r")
    print("\n")

    print("\t\tPreprocessing Data Complete.\n\n")



    print("\t\tWriting Preprocessed Data:\n")

    create_filesystem()
    write_data(sorted(data, key = lambda x: x[0]), "scaffold_domains_m13")

    print("\t\tPreprocessed Data Successfully Written.\n\n")
