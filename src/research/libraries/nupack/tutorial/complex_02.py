
from nupack import Complex, Model, Strand, complex_analysis

from utils.nupack import structure_free_energy, ensemble_free_energy

from apps.sdcsim.thermodynamics.energy import delta_G


TRANSLATOR = str.maketrans("ATGC", "TACG")

def main() -> None:
    print("\n")
    print("\tNUPACK Tutorial - Complex Analysis")
    print("\n")

    S = "CGTTGA"
    T = S.translate(TRANSLATOR)[::-1]
    # T = "GCAACT"

    A  = Strand(S, name = "Strand A")
    B  = Strand(T, name = "Strand B")

    complex1 = Complex(strands = [A, B])
    complex2 = Complex(strands = [A])
    complex3 = Complex(strands = [B])
    model1   = Model(material = "dna", kelvin = 310.15)

    results  = complex_analysis([complex1, complex2, complex3], model = model1, compute = ["pfunc"])

    print(f"     complex_analysis - dG: {(results[complex1].free_energy - (results[complex2].free_energy + results[complex3].free_energy)):.3f} (kcal/mol)")
    print(f" ensemble_free_energy - dG: {(ensemble_free_energy([S, T], 310.15) - (ensemble_free_energy([S], 310.15) + ensemble_free_energy([T], 310.15))):.3f} (kcal/mol)")
    print(f"structure_free_energy - dG: {(structure_free_energy(S, T, 310.15)):.3f} (kcal/mol)")
    print(f"              delta_G - dG: {(delta_G(S, T, 310.15)):.3f} (kcal/mol)")
    print()

    print(results)
    print()
