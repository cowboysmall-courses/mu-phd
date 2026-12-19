
from apps.sdcsim.domain.tile import Tile
from apps.sdcsim.thermodynamics import beta
from apps.sdcsim.thermodynamics.energy import delta_G_m, delta_G_rl, delta_G_assoc

from typing import Dict, List, Tuple

import itertools
import math




def partition_function(tiles: List[List[Tile]], T: float) -> float:
    """

        calculate the Partition Function of the tileset

        Parameters
        ----------
        tiles: List[List[Tile]]
            the tileset of the computation
        T: float
            the temperature in Kelvin

        Returns
        -------
        float
            the Partition Function of the tileset

    """
    N = len(tiles)
    K = max(len(t) for t in tiles)

    Z_curr: List[float] = [0] * K
    Z_prev: List[float] = [0] * K

    for j in range(len(tiles[0])):
        Z_curr[j] = math.exp( -beta(T) * (delta_G_m(tiles[0][j], T) + delta_G_assoc(T)) )

    for i in range(1, N):
        Z_prev  = Z_curr
        Z_curr  = [0] * K

        for j in range(len(tiles[i])):
            for m in range(len(tiles[i - 1])):
                Z_curr[j] += math.exp( -beta(T) * delta_G_rl(tiles[i - 1][m], tiles[i][j], T) ) * Z_prev[m]
            Z_curr[j] *= math.exp( -beta(T) * (delta_G_m(tiles[i][j], T) + delta_G_assoc(T)) )

    return sum(Z_curr)




def minimum_free_energy(tiles: List[List[Tile]], T: float) -> float:
    """

        calculate the Minimum Free Energy of the tileset

        Parameters
        ----------
        tiles: List[List[Tile]]
            the tileset of the computation
        T: float
            the temperature in Kelvin

        Returns
        -------
        float
            the Minimum Free Energy of the tileset

    """
    N = len(tiles)
    K = max(len(t) for t in tiles)

    M_curr: List[float] = [0] * K

    for j in range(len(tiles[0])):
        M_curr[j] = delta_G_m(tiles[0][j], T) + delta_G_assoc(T)

    for i in range(1, N):
        M_prev = M_curr
        M_curr = [0] * K

        for j in range(len(tiles[i])):
            M_curr[j] = delta_G_m(tiles[i][j], T) + delta_G_assoc(T) + min(M_prev[m] + delta_G_rl(tiles[i - 1][m], tiles[i][j], T) for m in range(len(tiles[i - 1])))

    return min(M_curr)




def minimum_free_energy_configuration(tiles: List[List[Tile]], T: float) -> Tuple[List[Tile], float]:
    """

        finds the configuration with the Minimum Free Energy of the provided tileset

        Parameters
        ----------
        tiles: List[List[Tile]]
            the tileset of the computation
        T: float
            the temperature in Kelvin

        Returns
        -------
        List[Tile]
            the configuration with the Minimum Free Energy of the provided tileset

    """
    N = len(tiles)
    K = max(len(t) for t in tiles)

    M: List[List[float]] = [[0 for _ in range(K)] for _ in range(N)]

    for j in range(len(tiles[0])):
        M[0][j] = delta_G_m(tiles[0][j], T) + delta_G_assoc(T)

    for i in range(1, N):
        for j in range(len(tiles[i])):
            M[i][j] = delta_G_m(tiles[i][j], T) + delta_G_assoc(T) + min(M[i - 1][m] + delta_G_rl(tiles[i - 1][m], tiles[i][j], T) for m in range(len(tiles[i - 1])))

    return [tiles[i][M[i].index(min(M[i]))] for i in range(len(M))], min(M[-1])




def minimum_free_energy_probability(tiles: List[List[Tile]], T: float) -> float:
    """

        finds the probability for the configuration of the Minimum Free Energy of the provided tileset

        Parameters
        ----------
        tiles: List[List[Tile]]
            the tileset of the computation
        T: float
            the temperature in Kelvin

        Returns
        -------
        float
            the probability for the configuration of the Minimum Free Energy of the provided tileset

    """
    return math.exp( -beta(T) * minimum_free_energy(tiles, T) ) / partition_function(tiles, T)




def free_energies(tiles: List[List[Tile]], T: float) -> Tuple[Dict[Tuple[int, ...], float], float]:
    """

        creates a dictionary of Boltzmann probabilities associated
        with each configuration, along with the Partition Function,
        of the provided tileset

        NOTE: this function has exponential time complexity -
        exponential in the number of positions - do not use!!!

        Parameters
        ----------
        tiles: List[List[Tile]]
            the tileset of the computation
        T: float
            the temperature in Kelvin

        Returns
        -------
        Dict[Tuple[int, ...], float]
            a dictionary of free energies keyed by configuration
        float
            the Partition Function of the tileset

    """
    N = len(tiles)
    C = {}
    Z = 0

    for c in itertools.product(*[range(len(t)) for t in tiles]):
        E = 1

        for i in range(N):
            E *= math.exp( -beta(T) * (delta_G_m(tiles[i][c[i] - 1], T) + delta_G_assoc(T)) )

        for i in range(1, N):
            E *= math.exp( -beta(T) * delta_G_rl(tiles[i - 1][c[i - 1] - 1], tiles[i][c[i] - 1], T) )

        C[c] = E
        Z   += E

    for c in C:
        C[c] /= Z

    return C, Z
