
from utils.statmech import structure_free_energy

from sdc.thermodynamics.energy import delta_G

from research.nupack.analysis import plot_result

import numpy as np


TRANSLATOR = str.maketrans("ATGC", "TACG")

def main() -> None:
    print("\n")
    print("\tNUPACK Analysis - Free Energy Comparison")
    print("\n")

    S1 = "CGTTGA"
    S2 = S1.translate(TRANSLATOR)[::-1]

    TL = np.linspace(273.15, 343.15, num = 100).tolist()

    E = []
    for T in TL:
        E.append((structure_free_energy(S1, S2, T) - delta_G(S1, S2, T)) / T)

    plot_result(TL, E, "analysis", "analysis_03", "Difference Between Free Energy Calculations - Divided By Temperature")
    print()
