
from seqgen.data import read_data

import bisect


def main() -> None:
    data     = read_data("m13_energy")

    e_start  = -25.00
    e_step   =   0.25
    s_size   =  11

    selected = set()
    scaffold = []

    while len(scaffold) < s_size:
        i = bisect.bisect_right(data, e_start, key = lambda x: x[0])

        while True:
            if data[i][4] in selected:
                i += 1
            else:
                scaffold.append(data[i][4])
                selected.add(data[i][4])
                break

        e_start += e_step

    print("\n")
    print("\tSequence Designer - Generating a Scaffold")
    print("\n")

    print(" ".join(scaffold))
