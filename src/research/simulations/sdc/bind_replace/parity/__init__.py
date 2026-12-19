
from research.simulations.sdc import Tile


ANCHOR = Tile(0, 1, "10", "10", 0, 1)

TILES = [
    Tile(0, 1, "10", "01", 1, 1),
    Tile(1, 0, "10", "01", 1, 0),
    Tile(0, 1, "01", "00", 2, 1),
    Tile(1, 0, "01", "00", 2, 0),
    Tile(1, 1, "00", "--", 3, 1),
    Tile(0, 0, "00", "--", 3, 0)
]

SOLUTION = [
    Tile(0, 1, "10", "10", 0, 1),
    Tile(1, 0, "10", "01", 1, 0),
    Tile(0, 1, "01", "00", 2, 1),
    Tile(1, 1, "00", "--", 3, 1)
]
