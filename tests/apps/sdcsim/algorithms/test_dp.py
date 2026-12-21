
from apps.sdcsim.algorithms.dp import minimum_free_energy, minimum_free_energy_configuration, minimum_free_energy_probability, partition_function, free_energies
from apps.sdcsim.domain.builders import TileBuilder
from apps.sdcsim.utils.files import read_sdc_tileset

import math




TA0 = TileBuilder(0,  "TCTTTCCAGAGCCTAATTTGCCAG GCTGAGAAGAGG", (0, 24, 12)).build()                       #  A0*
TA1 = TileBuilder(0,  "TCTTTCCAGAGCCTAATTTGCCAG GGCTTGGAAAGA", (0, 24, 12)).build()                       #  A2*
TB0 = TileBuilder(1,  "CCTCTTCTCAGC AGCGTCCAATACTGCGGAATCGTC GGTCAGGATGAG").build()                       # 0B0*
TB1 = TileBuilder(1,  "TCTTTCCAAGCC AGCGTCCAATACTGCGGAATCGTC AATGGTGGCATT").build()                       # 2B2*
TC0 = TileBuilder(2,  "CTCATCCTGACC ATAAATATTCATTGAATCCCCCTC GCTGAGAAGAGG").build()                       # 0C0*
TC1 = TileBuilder(2,  "AATGCCACCATT ATAAATATTCATTGAATCCCCCTC GGCTTGGAAAGA").build()                       # 2C2*
TDQ = TileBuilder(3,  "CCTCTTCTCAGC AAATGCTTTAAACAGTTCAGAAAA GGGTAGTGTGGAGAGGTGGG", (12, 24, 20)).build() # 0DQ*
TD  = TileBuilder(3,  "TCTTTCCAAGCC AAATGCTTTAAACAGTTCAGAAAA", (12, 24, 0)).build()                       # 2D

TD0 = TileBuilder(3,  "CCTCTTCTCAGC AAATGCTTTAAACAGTTCAGAAAA GGTCAGGATGAG").build()                       # 0D0*
TD1 = TileBuilder(3,  "TCTTTCCAAGCC AAATGCTTTAAACAGTTCAGAAAA AATGGTGGCATT").build()                       # 2D2*
TE0 = TileBuilder(4,  "CTCATCCTGACC CGAGAATGACCATAAATCAAAAAT GCTGAGAAGAGG").build()                       # 0E0*
TE1 = TileBuilder(4,  "AATGCCACCATT CGAGAATGACCATAAATCAAAAAT GGCTTGGAAAGA").build()                       # 2E2*
Tf0 = TileBuilder(5,  "CCTCTTCTCAGC CAGGTCTTTACCCTGACTATTATA GGTCAGGATGAG").build()                       # 0f0*
Tf1 = TileBuilder(5,  "TCTTTCCAAGCC CAGGTCTTTACCCTGACTATTATA AATGGTGGCATT").build()                       # 2f2*
TF0 = TileBuilder(6,  "CTCATCCTGACC GTCAGAAGCAAAGCGGATTGCATC GCTGAGAAGAGG").build()                       # 0F0*
TF1 = TileBuilder(6,  "AATGCCACCATT GTCAGAAGCAAAGCGGATTGCATC GGCTTGGAAAGA").build()                       # 2F2*
TG0 = TileBuilder(7,  "CCTCTTCTCAGC AAAAAGATTAAGAGGAAGCCCGAA GGTCAGGATGAG").build()                       # 0G0*
TG1 = TileBuilder(7,  "TCTTTCCAAGCC AAAAAGATTAAGAGGAAGCCCGAA AATGGTGGCATT").build()                       # 2G2*
TH0 = TileBuilder(8,  "CTCATCCTGACC AGACTTCAAATATCGCGTTTTAAT GCTGAGAAGAGG").build()                       # 0H0*
TH1 = TileBuilder(8,  "AATGCCACCATT AGACTTCAAATATCGCGTTTTAAT GGCTTGGAAAGA").build()                       # 2H2*
TI0 = TileBuilder(9,  "CCTCTTCTCAGC TCGAGCTTCAAAGCGAACCAGACC GGTCAGGATGAG").build()                       # 0I0*
TI1 = TileBuilder(9,  "TCTTTCCAAGCC TCGAGCTTCAAAGCGAACCAGACC AATGGTGGCATT").build()                       # 2I2*
TJ0 = TileBuilder(10, "CTCATCCTGACC GGAAGCAAACTCCAACAGGTCAGG GCTGAGAAGAGG").build()                       # 0J0*
TJ1 = TileBuilder(10, "AATGCCACCATT GGAAGCAAACTCCAACAGGTCAGG GGCTTGGAAAGA").build()                       # 2J2*
TKQ = TileBuilder(11, "CCTCTTCTCAGC ATTAGAGAGTACCTTTAATTGCTC GGGTAGTGTGGAGAGGTGGG", (12, 24, 20)).build() # 0KQ*
TK  = TileBuilder(11, "TCTTTCCAAGCC ATTAGAGAGTACCTTTAATTGCTC", (12, 24, 0)).build()                       # 2K




def test_partition_function__bitcopy_4pos_0():
    tileset = [[builder.build() for builder in layer] for layer in read_sdc_tileset("./data/sdcsim/1D/tiles/bitcopy_04pos_0.json")]
    Z = partition_function(tileset, 273.15 + 37)
    assert math.isclose(Z, 55.604, abs_tol = 0.001)

def test_partition_function__bitcopy_4pos_1():
    tileset = [[builder.build() for builder in layer] for layer in read_sdc_tileset("./data/sdcsim/1D/tiles/bitcopy_04pos_1.json")]
    Z = partition_function(tileset, 273.15 + 37)
    assert math.isclose(Z, 55.612, abs_tol = 0.001)


def test_partition_function__bitcopy_11pos_0():
    tileset = [[builder.build() for builder in layer] for layer in read_sdc_tileset("./data/sdcsim/1D/tiles/bitcopy_11pos_0.json")]
    Z = partition_function(tileset, 273.15 + 37)
    assert math.isclose(Z, 389147.454, abs_tol = 0.001)

def test_partition_function__bitcopy_11pos_1():
    tileset = [[builder.build() for builder in layer] for layer in read_sdc_tileset("./data/sdcsim/1D/tiles/bitcopy_11pos_1.json")]
    Z = partition_function(tileset, 273.15 + 37)
    assert math.isclose(Z, 389201.872, abs_tol = 0.001)




def test_minimum_free_energy__bitcopy_4pos_0():
    tileset = [[builder.build() for builder in layer] for layer in read_sdc_tileset("./data/sdcsim/1D/tiles/bitcopy_04pos_0.json")]
    mfe = minimum_free_energy(tileset, 273.15 + 37)
    assert math.isclose(mfe, -152.454, abs_tol = 0.001)

def test_minimum_free_energy__bitcopy_4pos_1():
    tileset = [[builder.build() for builder in layer] for layer in read_sdc_tileset("./data/sdcsim/1D/tiles/bitcopy_04pos_1.json")]
    mfe = minimum_free_energy(tileset, 273.15 + 37)
    assert math.isclose(mfe, -152.103, abs_tol = 0.001)


def test_minimum_free_energy__bitcopy_11pos_0():
    tileset = [[builder.build() for builder in layer] for layer in read_sdc_tileset("./data/sdcsim/1D/tiles/bitcopy_11pos_0.json")]
    mfe = minimum_free_energy(tileset, 273.15 + 37)
    assert math.isclose(mfe, -484.441, abs_tol = 0.001)

def test_minimum_free_energy__bitcopy_11pos_1():
    tileset = [[builder.build() for builder in layer] for layer in read_sdc_tileset("./data/sdcsim/1D/tiles/bitcopy_11pos_1.json")]
    mfe = minimum_free_energy(tileset, 273.15 + 37)
    assert math.isclose(mfe, -483.219, abs_tol = 0.001)




def test_minimum_free_energy_configuration__bitcopy_4pos_0():
    tileset = [[builder.build() for builder in layer] for layer in read_sdc_tileset("./data/sdcsim/1D/tiles/bitcopy_04pos_0.json")]
    configuration, mfe = minimum_free_energy_configuration(tileset, 273.15 + 37)
    assert configuration == [TA0, TB0, TC0, TDQ]
    assert math.isclose(mfe, -152.454, abs_tol = 0.001)

def test_minimum_free_energy_configuration__bitcopy_4pos_1():
    tileset = [[builder.build() for builder in layer] for layer in read_sdc_tileset("./data/sdcsim/1D/tiles/bitcopy_04pos_1.json")]
    configuration, mfe = minimum_free_energy_configuration(tileset, 273.15 + 37)
    assert configuration == [TA1, TB1, TC1, TD]
    assert math.isclose(mfe, -152.103, abs_tol = 0.001)


def test_minimum_free_energy_configuration__bitcopy_11pos_0():
    tileset = [[builder.build() for builder in layer] for layer in read_sdc_tileset("./data/sdcsim/1D/tiles/bitcopy_11pos_0.json")]
    configuration, mfe = minimum_free_energy_configuration(tileset, 273.15 + 37)
    assert configuration == [TA0, TB0, TC0, TD0, TE0, Tf0, TF0, TG0, TH0, TI0, TJ0, TKQ]
    assert math.isclose(mfe, -484.441, abs_tol = 0.001)

def test_minimum_free_energy_configuration__bitcopy_11pos_1():
    tileset = [[builder.build() for builder in layer] for layer in read_sdc_tileset("./data/sdcsim/1D/tiles/bitcopy_11pos_1.json")]
    configuration, mfe = minimum_free_energy_configuration(tileset, 273.15 + 37)
    assert configuration == [TA1, TB1, TC1, TD1, TE1, Tf1, TF1, TG1, TH1, TI1, TJ1, TK]
    assert math.isclose(mfe, -483.219, abs_tol = 0.001)




def test_free_energies__bitcopy_4pos_0():
    tileset = [[builder.build() for builder in layer] for layer in read_sdc_tileset("./data/sdcsim/1D/tiles/bitcopy_04pos_0.json")]
    C, Z = free_energies(tileset, 273.15 + 37)
    assert len(C) == 2 * 3 * 3 * 3
    assert math.isclose(Z, 55.604, abs_tol = 0.001)

def test_free_energies__bitcopy_4pos_1():
    tileset = [[builder.build() for builder in layer] for layer in read_sdc_tileset("./data/sdcsim/1D/tiles/bitcopy_04pos_1.json")]
    C, Z = free_energies(tileset, 273.15 + 37)
    assert len(C) == 2 * 3 * 3 * 3
    assert math.isclose(Z, 55.612, abs_tol = 0.001)



def test_minimum_free_energy_probability__bitcopy_4pos_0():
    tileset = [[builder.build() for builder in layer] for layer in read_sdc_tileset("./data/sdcsim/1D/tiles/bitcopy_04pos_0.json")]
    probability = minimum_free_energy_probability(tileset, 273.15 + 37)
    assert math.isclose(probability, 0.019, abs_tol = 0.001)

