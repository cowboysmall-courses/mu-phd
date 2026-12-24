
import sys

from research.simulations.sdc.bind_replace import SDCBindReplaceSimulation, print_results, plot_results
from research.simulations.sdc.bind_replace.bitcopy import ANCHOR, TILES, SOLUTION


SCAFFOLDS = 5000
TIMESTEPS = 250

def main() -> None:
    print("\n")
    print("\tA Simulation of Scaffolded DNA Computer (Bind / Replace) - Bitcopy")
    print("\n")

    iters = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    data  = SDCBindReplaceSimulation(SCAFFOLDS, ANCHOR, TILES, SOLUTION, iters, TIMESTEPS).run()

    print_results(iters, SCAFFOLDS, data)
    plot_results(iters, SCAFFOLDS, TIMESTEPS, data, "SDC (Bind / Replace) - Time Evolution of BitCopy Computation", "sdc", "bind_replace", "bitcopy")
