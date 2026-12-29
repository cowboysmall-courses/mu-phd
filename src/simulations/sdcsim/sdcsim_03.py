
from sdcsim.onedsdc import OneDSDCSimulation
from sdcsim.plots import plot_result
from sdcsim.temperature import Protocol, Stage


def main() -> None:
    scaffold = ("CGTAACCACCACACCCGCCGCGCT AACCACCACCAGAGCCGCCGCCAG TGAATCGGCCAACGCGCGGGGAGA CTGCGCGTAACCACCACACCCGCC GGGGCGCGAGCTGAAAAGGTGGCA", 1000)

    tileset = [
        # [("------------", "TCTTTCCAGAGCCTAATTTGCCAG", "GCTGAGAAGAGG", 0, 20000)],
        [("------------", "TCTTTCCAGAGCCTAATTTGCCAG", "GGCTTGGAAAGA", 0, 20000)],
        [("CCTCTTCTCAGC", "AGCGTCCAATACTGCGGAATCGTC", "GGTCAGGATGAG", 1, 20000), ("TCTTTCCAAGCC", "AGCGTCCAATACTGCGGAATCGTC", "AATGGTGGCATT", 1, 20000)],
        [("CTCATCCTGACC", "ATAAATATTCATTGAATCCCCCTC", "GCTGAGAAGAGG", 2, 20000), ("AATGCCACCATT", "ATAAATATTCATTGAATCCCCCTC", "GGCTTGGAAAGA", 2, 20000)],
        [("CCTCTTCTCAGC", "AAATGCTTTAAACAGTTCAGAAAA", "GGGTAGTGTGGAGAGGTGGG", 3, 20000), ("TCTTTCCAAGCC", "AAATGCTTTAAACAGTTCAGAAAA", "------------", 3, 20000)],
        # [("TTGGGATGCGAAGGGATGGT", "CGAGAATGACCATAAATCAAAAAT", 4, 1000)]
    ]

    proto = Protocol([
        Stage(80, 80,  25000, 0.25),
        Stage(80, 20, 225000, 3.25),
        Stage(20, 20,  50000, 0.5)
    ])

    solution = [1, 2, 2, 2]


    print("\n")
    print("\tSDCSim - SeqGen Scaffold - High Output")
    print("\n")

    data = OneDSDCSimulation(scaffold, tileset, proto, solution).run(1, proto.get_steps())
    plot_result(data[1]["hi"], data[1]["lo"], proto.get_times(), proto.get_temperatures(), "seqgen", "simulation_seqgen_01", "SDCSim - SeqGen Scaffold - High Output")

    print("\n")
    print("\tSimulation Completed.")
    print("\n")
