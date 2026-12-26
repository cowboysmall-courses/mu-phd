
from utils.functions import repeat_function

from dnalib.utils import complement, generate_strand

from typing import List, Tuple


def create_vertex_strands(length: int, count: int) -> List[str]:
    """

        creates a specified number of vertex strands of specific length

        Parameters
        ----------
        length: int
            the lenght of the generated vertex strands
        count: int
            the number of the generated vertex strands

        Returns
        -------
        List[str]
            the generated vertex strands

    """
    return repeat_function(generate_strand, count, length)


def create_edge_strands(strands: List[str], edges: List[Tuple], length: int) -> List[str]:
    """

        creates a specified number of edge strands from the edges

        Parameters
        ----------
        strands: List[str]
            the list of vertex strands to construct the edge strands from
        edges: List[Tuple]
            the edges of the graph
        length: int
            the lenght of a vertex strand

        Returns
        -------
        List[str]
            the list of edge strands

    """
    return [strands[v1][-(length//2):] + strands[v2][:(length//2)] for (v1, v2) in edges]


def create_paths(vertex_strands: List[str], edge_strands: List[str], in_strand: str, out_strand: str, length: int) -> List[List[str]]:
    """

        create paths from a list of vertex strands according to the provided edge strands

        Parameters
        ----------
        vertex_strands: List[str]
            the list of vertex strands
        edge_strands: List[str]
            the list of edge strands
        in_strand: str
            the in strand
        out_strand: str
            the out strand
        length: int
            the lenght of a vertex strand

        Returns
        -------
        List[List[str]]
            the list of paths


    """
    paths = []
    edges = set(edge_strands)

    path  = [in_strand]
    for strand in vertex_strands:
        edge = complement(path[-1][-(length//2):] + strand[:(length//2)])
        if edge in edges:
            path.append(strand)

        if path[-1] == out_strand:
            paths.append(path)
            path = [in_strand]

    return paths

