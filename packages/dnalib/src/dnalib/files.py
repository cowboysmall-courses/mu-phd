
def read_dna_from_file(path: str) -> str:
    """

        reads a dna string from a file

        Parameters
        ----------
        path: str
            the path to the file

        Returns
        -------
        str
            the dna string

    """
    lines = []

    with open(path, "r") as file:
        for line in file:
            lines.append(line.strip())

    return "".join(lines)
