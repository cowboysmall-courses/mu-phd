
from dnalib.utils import complement

from typing import Tuple


class Tile:

    def __init__(self, layer: int, left: str, middle: str, right: str, concentration: int = 1):
        self.layer = layer
        self.left = left
        self.middle = middle
        self.right = right
        self.concentration = concentration

        self._left_c = complement(self.left)
        self._middle_c = complement(self.middle)
        self._right_c = complement(self.right)



    def get_layer(self) -> int:
        """

            get the layer the tile occupies

            Returns
            -------
            int
                the layer the tile occupies

        """
        return self.layer

    def get_left(self) -> str:
        """

            get the left compute domain

            Returns
            -------
            str
                the left compute domain

        """
        return self.left

    def get_left_complement(self) -> str:
        """

            get the complement of the left compute domain

            Returns
            -------
            str
                the complement of the left compute domain

        """
        return self._left_c

    def get_middle(self) -> str:
        """

            get the middle domain

            Returns
            -------
            str
                the middle domain

        """
        return self.middle

    def get_middle_complement(self) -> str:
        """

            get the complement of the middle domain

            Returns
            -------
            str
                the complement of the middle domain

        """
        return self._middle_c

    def get_right(self) -> str:
        """

            get the right compute domain

            Returns
            -------
            str
                the right compute domain

        """
        return self.right

    def get_right_complement(self) -> str:
        """

            get the right compute domain

            Returns
            -------
            str
                the right compute domain

        """
        return self._right_c



    def __repr__(self):
        return f"{self.layer}: {self.left}-{self.middle}-{self.right}"

    def __eq__(self, other):
        if not isinstance(other, Tile):
            return NotImplemented
        return (self.layer, self.left, self.middle, self.right) == (other.layer, other.left, other.middle, other.right)

    def __hash__(self):
        return hash((self.layer, self.left, self.middle, self.right))




class NullTile(Tile):

    def __init__(self, layer: int):
        super().__init__(layer, "", "", "")




class TileBuilder:

    def __init__(self, layer: int, strand: str, layout: Tuple = (12, 24, 12), concentration: int = 1):
        self.layer  = layer
        self.strand = strand
        self.layout = layout
        self.concentration = concentration

        self._count = 0



    def get_layer(self) -> int:
        """

            get the layer the tile occupies

            Returns
            -------
            int
                the layer the tile occupies

        """
        return self.layer

    def get_strand(self) -> str:
        """

            get the underlying strand of the tile

            Returns
            -------
            str
                the underlying strand of the tile

        """
        return self.strand

    def get_layout(self) -> Tuple:
        """

            get the tile layout

            Returns
            -------
            Tuple
                the tile layout

        """
        return self.layout

    def get_concentration(self) -> int:
        """

            get the initial tile concentration

            Returns
            -------
            int
                the initial tile concentration

        """
        return self.concentration



    def build(self) -> Tile:
        """

            retrieves the next tile

            Returns
            -------
            Tile
                the next tile

        """
        if self.strand == "" or self.layout == (0, 0, 0):
            return NullTile(self.layer)

        assert self._count < self.concentration

        strand = self.strand.replace(" ", "")
        left   = strand[:self.layout[0]]
        middle = strand[self.layout[0]:self.layout[0] + self.layout[1]]
        right  = strand[self.layout[0] + self.layout[1]:]
        self._count += 1

        return Tile(self.layer, left, middle, right, self.concentration)



    def __repr__(self):
        return self.strand

    def __eq__(self, other):
        if not isinstance(other, TileBuilder):
            return NotImplemented
        return (self.layer, self.strand, self.layout, self.concentration) == (other.layer, other.strand, other.layout, other.concentration)

    def __hash__(self):
        return hash((self.layer, self.strand, self.layout, self.concentration))

