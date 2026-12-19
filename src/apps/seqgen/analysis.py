
from statistics import mean, median, stdev, variance

from apps.seqgen import read_data


def main() -> None:
    print("\n")
    print("\t\tSequence Designer - Data Analysis\n\n")



    print("\t\tAnalysing Data:\n")

    snrg = [x[0] for x in read_data("scaffold_domains_m13")]

    print(f"\t\t\tData Points: {len(snrg):>10}")
    print(f"\t\t\t       Mean: {mean(snrg):>10.4f}")
    print(f"\t\t\t     Median: {median(snrg):>10.4f}")
    print(f"\t\t\t        Min: {min(snrg):>10.4f}")
    print(f"\t\t\t        Max: {max(snrg):>10.4f}")
    print(f"\t\t\t    Std Dev: {stdev(snrg):>10.4f}")
    print(f"\t\t\t   Variance: {variance(snrg):>10.4f}")

    print("\n")

    print("\t\tData Analysis Complete.\n\n")
