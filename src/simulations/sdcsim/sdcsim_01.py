
from sdcsim.onedsdc import OneDSDCSimulation
from sdcsim.plots import plot_result
from sdcsim.temperature import Protocol, Stage


def main() -> None:
    scaffold = ("CGTAACCACCACACCCGCCGCGCT AACCACCACCAGAGCCGCCGCCAG TGAATCGGCCAACGCGCGGGGAGA CTGCGCGTAACCACCACACCCGCC GGGGCGCGAGCTGAAAAGGTGGCA", 1000)

    tileset = [
        # [("------------", "TGCCACCTTTTCAGCTCGCGCCCC", "GCTGAGAAGAGG", 0, 20000)],
        [("------------", "TGCCACCTTTTCAGCTCGCGCCCC", "GGCTTGGAAAGA", 0, 20000)],
        [("CCTCTTCTCAGC", "GGCGGGTGTGGTGGTTACGCGCAG", "GGTCAGGATGAG", 1, 20000), ("TCTTTCCAAGCC", "GGCGGGTGTGGTGGTTACGCGCAG", "AATGGTGGCATT", 1, 20000)],
        [("CTCATCCTGACC", "TCTCCCCGCGCGTTGGCCGATTCA", "GCTGAGAAGAGG", 2, 20000), ("AATGCCACCATT", "TCTCCCCGCGCGTTGGCCGATTCA", "GGCTTGGAAAGA", 2, 20000)],
        [("CCTCTTCTCAGC", "CTGGCGGCGGCTCTGGTGGTGGTT", "GGGTAGTGTGGAGAGGTGGG", 3, 20000), ("TCTTTCCAAGCC", "CTGGCGGCGGCTCTGGTGGTGGTT", "------------", 3, 20000)],
        # [("TTGGGATGCGAAGGGATGGT", "AGCGCGGCGGGTGTGGTGGTTACG", 4, 1000)]
    ]

    proto = Protocol([
        Stage(80, 80,  25000, 0.25),
        Stage(80, 20, 225000, 3.25),
        Stage(20, 20,  50000, 0.5)
    ])

    solution = [1, 2, 2, 2]


    print("\n")
    print("\tSDCSim - Paper Scaffold - High Output")
    print("\n")

    data = OneDSDCSimulation(scaffold, tileset, proto, solution).run(1, proto.get_steps())
    plot_result(data[1]["hi"], data[1]["lo"], proto.get_times(), proto.get_temperatures(), "paper", "simulation_paper_01", "SDCSim - Paper Scaffold - High Output")

    print("\n")
    print("\tSimulation Completed.")
    print("\n")
