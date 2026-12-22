
from apps.sdcsim.thermodynamics import k_f, u_0, beta
from apps.sdcsim.thermodynamics.energy import delta_G_rl, delta_G_m

from apps.sdcsim.domain.tile import Tile

import math


def rate_attach(C: int) -> float:
    """

        calculate the attachment rate

        Parameters
        ----------
        C: int
            the tile concentration

        Returns
        -------
        float
            the attachment rate

    """
    return k_f * C




def rate_detach(left: Tile, middle: Tile, right: Tile, T: float) -> float:
    """

        calculate the detachment rate

        Parameters
        ----------
        left: Tile
            the tile immediately to the left of the middle tile
        middle: Tile
            the middle tile
        right: Tile
            the tile immediately to the right of the middle tile
        T: float
            the temperature in Kelvin

        Returns
        -------
        float
            the detachment rate

    """
    return k_f * u_0 * math.exp( beta(T) * (delta_G_rl(left, middle, T) + delta_G_m(middle, T) + delta_G_rl(middle, right, T)) )
