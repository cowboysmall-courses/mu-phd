
from apps.sdcsim import SDCSimulation, plot_result


def main() -> None:
    scaffold = "CGTAACCACCACACCCGCCGCGCT AACCACCACCAGAGCCGCCGCCAG TGAATCGGCCAACGCGCGGGGAGA CTGCGCGTAACCACCACACCCGCC GGGGCGCGAGCTGAAAAGGTGGCA".split(" ")[::-1]
    tileset = [
        # [("------------", "TGCCACCTTTTCAGCTCGCGCCCC", "GCTGAGAAGAGG", 0, 20000)],
        [("------------", "TGCCACCTTTTCAGCTCGCGCCCC", "GGCTTGGAAAGA", 0, 20000)],
        [("CCTCTTCTCAGC", "GGCGGGTGTGGTGGTTACGCGCAG", "GGTCAGGATGAG", 1, 20000), ("TCTTTCCAAGCC", "GGCGGGTGTGGTGGTTACGCGCAG", "AATGGTGGCATT", 1, 20000)],
        [("CTCATCCTGACC", "TCTCCCCGCGCGTTGGCCGATTCA", "GCTGAGAAGAGG", 2, 20000), ("AATGCCACCATT", "TCTCCCCGCGCGTTGGCCGATTCA", "GGCTTGGAAAGA", 2, 20000)],
        [("CCTCTTCTCAGC", "CTGGCGGCGGCTCTGGTGGTGGTT", "GGGTAGTGTGGAGAGGTGGG", 3, 20000), ("TCTTTCCAAGCC", "CTGGCGGCGGCTCTGGTGGTGGTT", "------------", 3, 20000)],

        # [("TTGGGATGCGAAGGGATGGT", "AGCGCGGCGGGTGTGGTGGTTACG", 4, 1000)]
    ]
    solution = [1, 2, 2, 2]

    print("\n")
    print("\tSDCSim - Paper Scaffold - High Output")
    print("\n")

    data = SDCSimulation(scaffold, 1000, tileset, solution, 1, 500000).run()

    plot_result(data["high"], data["low"], data["temperatures"], data["time"], "paper", "simulation_paper_01", "SDCSim - Paper Scaffold - High Output")

    print("\n\n")
    print("\t  Simulation Completed.   ")
    print("\n")
