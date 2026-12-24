
from sdc.domain.tile import NullTile, Tile

from dnalib.utils import reverse_complement
from dnalib.energy import delta_G

from typing import Callable

import functools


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
