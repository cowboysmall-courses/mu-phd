
from utils.nupack import structure_free_energy

from apps.sdcsim.thermodynamics.energy import delta_G

from research.libraries.nupack.analysis import plot_result

import numpy as np


TRANSLATOR = str.maketrans("ATGC", "TACG")

def main() -> None:
    print("\n")
    print("\tNUPACK Analysis - Free Energy Comparison")
    print("\n")


    print("\t\tComparing Free Energy:\n")

    S1 = "CGTTGA"
    S2 = S1.translate(TRANSLATOR)[::-1]

    TL = np.linspace(0, 70, num = 100).tolist()

    DE = []
    for T in TL:
        DE.append((structure_free_energy(S1, S2, 273.15 + T) - delta_G(S1, S2, 273.15 + T)) / (273.15 + T))

    plot_result(TL, DE, "analysis", "analysis_03", "Difference Between Free Energy Calculations - Divided By Temperature")

    print("\t\tFree Energy Compparison Complete.\n\n")
