
from dnalib.utils import reverse_complement

import numpy as np
import numpy.typing as npt


def lcs_array(S1: str, S2: str) -> npt.NDArray:
    L1 = len(S1)
    L2 = len(S2)

    M  = np.zeros((L1 + 1, L2 + 1), dtype = object)

    for i in range(1, L1 + 1):
        for j in range(1, L2 + 1):
            if S1[i - 1] == S2[j - 1]:
                M[i, j] = M[i - 1, j - 1] + 1
            else:
                M[i, j] = max(M[i - 1, j], M[i, j - 1])

    return M


def lcs_string(M, S1, S2, i, j) -> str:
    if i == 0 or j == 0:
        return ""

    if S1[i - 1] == S2[j - 1]:
        return lcs_string(M, S1, S2, i - 1, j - 1) + S1[i - 1]

    if M[i, j - 1] > M[i - 1, j]:
        return lcs_string(M, S1, S2, i, j - 1)
    else:
        return lcs_string(M, S1, S2, i - 1, j)


def lcs_structure(S1: str, S2: str, L1: int, L2: int) -> str:
    T = []

    i = 0
    j = 0
    while i < L1:
        if j < L2 and S1[i] == S2[j]:
            T.append("(" if j < L2 // 2 else ")")
            j += 1
        else:
            T.append(".")
        i += 1

    return "".join(T)


def main() -> None:
    print("\n")
    print("\tDP: Longest Common Subsequence Problem - \n")
    print("\n")

    S1 = "TATTAAGCGCGGCGGGTGTTGTGGTTACGCGCAGCGTGACCGCTACACTTGCCAGCGCCCTAGCGCCCGCTCCTTTCGCT"
    S2 = reverse_complement(S1)
    M  = lcs_array(S1, S2)

    L1 = len(S1)
    S3 = lcs_string(M, S1, S2, L1, L1)

    L3 = len(S3)
    S4 = lcs_structure(S1, S3, L1, L3)

    print(S1)
    print(S4)
