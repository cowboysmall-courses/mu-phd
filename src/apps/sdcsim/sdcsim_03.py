
from apps.sdcsim import SDCSimulation, plot_result


def main() -> None:
    scaffold = "ATTTTTGATTTATGGTCATTCTCG TTTTCTGAACTGTTTAAAGCATTT GAGGGGGATTCAATGAATATTTAT GACGATTCCGCAGTATTGGACGCT CTGGCAAATTAGGCTCTGGAAAGA".split(" ")[::-1]
    tileset = [
        # [("------------", "TCTTTCCAGAGCCTAATTTGCCAG", "GCTGAGAAGAGG", 0, 20000)],
        [("------------", "TCTTTCCAGAGCCTAATTTGCCAG", "GGCTTGGAAAGA", 0, 20000)],
        [("CCTCTTCTCAGC", "AGCGTCCAATACTGCGGAATCGTC", "GGTCAGGATGAG", 1, 20000), ("TCTTTCCAAGCC", "AGCGTCCAATACTGCGGAATCGTC", "AATGGTGGCATT", 1, 20000)],
        [("CTCATCCTGACC", "ATAAATATTCATTGAATCCCCCTC", "GCTGAGAAGAGG", 2, 20000), ("AATGCCACCATT", "ATAAATATTCATTGAATCCCCCTC", "GGCTTGGAAAGA", 2, 20000)],
        [("CCTCTTCTCAGC", "AAATGCTTTAAACAGTTCAGAAAA", "GGGTAGTGTGGAGAGGTGGG", 3, 20000), ("TCTTTCCAAGCC", "AAATGCTTTAAACAGTTCAGAAAA", "------------", 3, 20000)],

        # [("TTGGGATGCGAAGGGATGGT", "CGAGAATGACCATAAATCAAAAAT", 4, 1000)]
    ]
    solution = [1, 2, 2, 2]

    print("\n")
    print("\tSDCSim - SeqGen Scaffold - High Output")
    print("\n")

    data = SDCSimulation(scaffold, 1000, tileset, solution, 1, 500000).run()

    plot_result(data["high"], data["low"], data["temperatures"], data["time"], "seqgen", "simulation_seqgen_01", "SDCSim - SeqGen Scaffold - High Output")

    print("\n\n")
    print("\t  Simulation Completed.   ")
    print("\n")
