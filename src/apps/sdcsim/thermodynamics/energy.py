
from apps.sdcsim.domain.tile import NullTile, Tile
from apps.sdcsim.thermodynamics import WCDB, MMDB, ATTA, INIT, SYMC, TATP

from utils.dna import is_self_complementary, reverse_complement

from typing import Callable

import functools




def delta_G(strand1: str, strand2: str, T: float) -> float:
    """

        calculates the Free Energy of two strands using
        the folowing database of values associated with nearest neighbours:

                                        D_H                 D_S             D_G

                                Kcal mol^-1     cal K^-1 mol^-1     kcal mol^-1

            AA/TT                      −7.6               −21.3           −1.00
            AT/TA                      −7.2               −20.4           −0.88
            TA/AT                      −7.2               −21.3           −0.58
            CA/GT                      −8.5               −22.7           −1.45
            GT/CA                      −8.4               −22.4           −1.44
            CT/GA                      −7.8               −21.0           −1.28
            GA/CT                      −8.2               −22.2           −1.30
            CG/GC                     −10.6               −27.2           −2.17
            GC/CG                      −9.8               −24.4           −2.24
            GG/CC                      −8.0               −19.9           −1.84

            Initiation                 +0.2                −5.7           +1.96
            Symmetry correction         0.0                −1.4           +0.43
            Terminal AT penalty        +2.2                +6.9           +0.05

        taken from SantaLucia, Hicks (2004)

        Parameters
        ----------
        strand1: str
            the first strand - in 5' -> 3'
        strand2: str
            the second strand - in 3' -> 5'
        T: float
            the temperature in Kelvin

        Returns
        -------
        float
            the Free Energy of binding

    """
    strand2 = strand2[::-1]

    D_G = 0

    # G_initiation
    D_G += INIT[0] - ((T * INIT[1]) / 1000)

    # G_symmetry
    if is_self_complementary(strand1):
        D_G += SYMC[0] - ((T * SYMC[1]) / 1000)

    # G_stack
    for i in range(len(strand1) - 1):
        seq1 = strand1[i:i + 2]
        seq2 = strand2[i:i + 2]

        if is_wc_pair(seq1, seq2):
            D_G += calculate_wc_pair(seq1, seq2, T)
        else:
            D_G += calculate_mm_pair(seq1, seq2, T)

    # G_AT_terminal - start
    if (strand1[0], strand2[0]) in ATTA:
        D_G += TATP[0] - ((T * TATP[1]) / 1000)

    # G_AT_terminal - end
    if (strand1[-1], strand2[-1]) in ATTA:
        D_G += TATP[0] - ((T * TATP[1]) / 1000)

    return D_G




def is_wc_pair(seq1: str, seq2: str) -> bool:
    """

        checks to see if the two sequences are Watson-Crick pairs

        Parameters
        ----------
        seq1: str
            the first sequence
        seq2: str
            the second sequence

        Returns
        -------
        boolean
            true if the two sequences are Watson-Crick pairs, false otherwise

    """
    return (seq1, seq2) in WCDB




def calculate_wc_pair(seq1: str, seq2: str, T: float) -> float:
    """

        calculate the Energy of binding the Watson-Crick pair

        Parameters
        ----------
        seq1: str
            the first sequence
        seq2: str
            the second sequence
        T: float
            the temperature in Kelvin

        Returns
        -------
        float
            the Energy of binding the Watson-Crick pair

    """
    D_H, D_S = WCDB[(seq1, seq2)]
    return D_H - ((T * D_S) / 1000)




def calculate_mm_pair(seq1: str, seq2: str, T: float) -> float:
    """

        calculate the Energy of binding the mismatched pair

        Parameters
        ----------
        seq1: str
            the first sequence
        seq2: str
            the second sequence
        T: float
            the temperature in Kelvin

        Returns
        -------
        float
            the Energy of binding the mismatched pair

    """
    block1 = (seq1, seq2)

    if block1 in MMDB:
        return MMDB[block1]
    else:
        block2 = (seq2[::-1], seq1[::-1])

        if block2 in MMDB:
            return MMDB[block2]
        else:
            return 0




def delta_G_rl(left: Tile, right: Tile, T: float) -> float:
    """

        calculates the Free Energy of binding two compute
        domains of consecutive tiles

        Parameters
        ----------
        left: Tile
            the first tile
        right: Tile
            the second tile
        T: float
            the temperature in Kelvin

        Returns
        -------
        float
            the Free Energy of binding

    """
    if isinstance(left, NullTile) or isinstance(right, NullTile):
        return 0
    return delta_G(left.get_right(), right.get_left(), T)




def delta_G_rl_pa(left: Tile, right: Tile) -> Callable[[float], float]:
    """

        returns a function that calculates the Free Energy of
        binding two compute domains of consecutive tiles - partial application

        Parameters
        ----------
        left: Tile
            the first tile
        right: Tile
            the second tile

        Returns
        -------
        Callable[[float], float]
            A function or callable that calculates the Free Energy
            of binding for a temperature T


    """
    @functools.cache
    def delta_G_rl_T(T: float) -> float:
        return delta_G_rl(left, right, T)
    return delta_G_rl_T




def delta_G_m(middle: Tile, T: float) -> float:
    """

        calculates the Free Energy of binding to a
        scaffold domains

        Parameters
        ----------
        middle: Tile
            the tile to bind to the scaffold
        T: float
            the temperature in Kelvin

        Returns
        -------
        float
            the Free Energy of binding

    """
    if isinstance(middle, NullTile):
        return 0
    return delta_G(middle.get_middle(), reverse_complement(middle.get_middle()), T)




def delta_G_m_pa(middle: Tile) -> Callable[[float], float]:
    """

        returns a function that calculates the Free Energy of
        binding to a scaffold domains - partial application

        Parameters
        ----------
        middle: Tile
            the tile to bind to the scaffold

        Returns
        -------
        Callable[[float], float]
            A function or callable that calculates the Free Energy
            of binding for a temperature T

    """
    @functools.cache
    def delta_G_m_T(T: float) -> float:
        return delta_G_m(middle, T)
    return delta_G_m_T




def delta_G_assoc(T: float) -> float:
    """

        calculates the Free Energy of association

        Parameters
        ----------
        T: float
            the temperature in Kelvin

        Returns
        -------
        float
            the Free Energy of association

    """
    # To be implemented...
    return 0
