
from sdc.domain.scaffold import ScaffoldBuilder
from sdc.domain.tile import TileBuilder
from sdc.utils.files import write_sdc_tileset, read_sdc_tileset


S0 = ScaffoldBuilder("ATTTTTGATTTATGGTCATTCTCG TTTTCTGAACTGTTTAAAGCATTT GAGGGGGATTCAATGAATATTTAT GACGATTCCGCAGTATTGGACGCT CTGGCAAATTAGGCTCTGGAAAGA")

TAN = TileBuilder(0,  "", (0, 0, 0))                                                              #  AN*
TA0 = TileBuilder(0,  "TCTTTCCAGAGCCTAATTTGCCAG GCTGAGAAGAGG", (0, 24, 12))                       #  A0*
TA1 = TileBuilder(0,  "TCTTTCCAGAGCCTAATTTGCCAG GGCTTGGAAAGA", (0, 24, 12))                       #  A2*

TBN = TileBuilder(1,  "", (0, 0, 0))                                                              # NBN*
TB0 = TileBuilder(1,  "CCTCTTCTCAGC AGCGTCCAATACTGCGGAATCGTC GGTCAGGATGAG")                       # 0B0*
TB1 = TileBuilder(1,  "TCTTTCCAAGCC AGCGTCCAATACTGCGGAATCGTC AATGGTGGCATT")                       # 2B2*

TCN = TileBuilder(2,  "", (0, 0, 0))                                                              # NCN*
TC0 = TileBuilder(2,  "CTCATCCTGACC ATAAATATTCATTGAATCCCCCTC GCTGAGAAGAGG")                       # 0C0*
TC1 = TileBuilder(2,  "AATGCCACCATT ATAAATATTCATTGAATCCCCCTC GGCTTGGAAAGA")                       # 2C2*

TDN = TileBuilder(3,  "", (0, 0, 0))                                                              # ND*
TDQ = TileBuilder(3,  "CCTCTTCTCAGC AAATGCTTTAAACAGTTCAGAAAA GGGTAGTGTGGAGAGGTGGG", (12, 24, 20)) # 0DQ*
TD  = TileBuilder(3,  "TCTTTCCAAGCC AAATGCTTTAAACAGTTCAGAAAA", (12, 24, 0))                       # 2D

TD0 = TileBuilder(3,  "CCTCTTCTCAGC AAATGCTTTAAACAGTTCAGAAAA GGTCAGGATGAG")                       # 0D0*
TD1 = TileBuilder(3,  "TCTTTCCAAGCC AAATGCTTTAAACAGTTCAGAAAA AATGGTGGCATT")                       # 2D2*

TEN = TileBuilder(4,  "", (0, 0, 0))                                                              # NEN*
TE0 = TileBuilder(4,  "CTCATCCTGACC CGAGAATGACCATAAATCAAAAAT GCTGAGAAGAGG")                       # 0E0*
TE1 = TileBuilder(4,  "AATGCCACCATT CGAGAATGACCATAAATCAAAAAT GGCTTGGAAAGA")                       # 2E2*

TfN = TileBuilder(5,  "", (0, 0, 0))                                                              # NfN*
Tf0 = TileBuilder(5,  "CCTCTTCTCAGC CAGGTCTTTACCCTGACTATTATA GGTCAGGATGAG")                       # 0f0*
Tf1 = TileBuilder(5,  "TCTTTCCAAGCC CAGGTCTTTACCCTGACTATTATA AATGGTGGCATT")                       # 2f2*

TFN = TileBuilder(6,  "", (0, 0, 0))                                                              # NFN*
TF0 = TileBuilder(6,  "CTCATCCTGACC GTCAGAAGCAAAGCGGATTGCATC GCTGAGAAGAGG")                       # 0F0*
TF1 = TileBuilder(6,  "AATGCCACCATT GTCAGAAGCAAAGCGGATTGCATC GGCTTGGAAAGA")                       # 2F2*

TGN = TileBuilder(7,  "", (0, 0, 0))                                                              # NGN*
TG0 = TileBuilder(7,  "CCTCTTCTCAGC AAAAAGATTAAGAGGAAGCCCGAA GGTCAGGATGAG")                       # 0G0*
TG1 = TileBuilder(7,  "TCTTTCCAAGCC AAAAAGATTAAGAGGAAGCCCGAA AATGGTGGCATT")                       # 2G2*

THN = TileBuilder(8,  "", (0, 0, 0))                                                              # NHN*
TH0 = TileBuilder(8,  "CTCATCCTGACC AGACTTCAAATATCGCGTTTTAAT GCTGAGAAGAGG")                       # 0H0*
TH1 = TileBuilder(8,  "AATGCCACCATT AGACTTCAAATATCGCGTTTTAAT GGCTTGGAAAGA")                       # 2H2*

TIN = TileBuilder(9,  "", (0, 0, 0))                                                              # NIN*
TI0 = TileBuilder(9,  "CCTCTTCTCAGC TCGAGCTTCAAAGCGAACCAGACC GGTCAGGATGAG")                       # 0I0*
TI1 = TileBuilder(9,  "TCTTTCCAAGCC TCGAGCTTCAAAGCGAACCAGACC AATGGTGGCATT")                       # 2I2*

TJN = TileBuilder(10,  "", (0, 0, 0))                                                             # NJN*
TJ0 = TileBuilder(10, "CTCATCCTGACC GGAAGCAAACTCCAACAGGTCAGG GCTGAGAAGAGG")                       # 0J0*
TJ1 = TileBuilder(10, "AATGCCACCATT GGAAGCAAACTCCAACAGGTCAGG GGCTTGGAAAGA")                       # 2J2*

TKN = TileBuilder(11,  "", (0, 0, 0))                                                             # NK*
TKQ = TileBuilder(11, "CCTCTTCTCAGC ATTAGAGAGTACCTTTAATTGCTC GGGTAGTGTGGAGAGGTGGG", (12, 24, 20)) # 0KQ*
TK  = TileBuilder(11, "TCTTTCCAAGCC ATTAGAGAGTACCTTTAATTGCTC", (12, 24, 0))                       # 2K


BITCOPY_04POS_0_TILES = [ [ TAN, TA0 ], [ TBN, TB0, TB1 ], [ TCN, TC0, TC1 ], [ TDN, TDQ, TD ] ]
BITCOPY_04POS_1_TILES = [ [ TAN, TA1 ], [ TBN, TB0, TB1 ], [ TCN, TC0, TC1 ], [ TDN, TDQ, TD ] ]
BITCOPY_11POS_0_TILES = [ [ TAN, TA0 ], [ TBN, TB0, TB1 ], [ TCN, TC0, TC1 ], [ TDN, TD0, TD1 ], [ TEN, TE0, TE1 ], [ TfN, Tf0, Tf1 ], [ TFN, TF0, TF1 ], [ TGN, TG0, TG1 ], [ THN, TH0, TH1 ], [ TIN, TI0, TI1 ], [ TJN, TJ0, TJ1 ], [ TKN, TKQ, TK ] ]
BITCOPY_11POS_1_TILES = [ [ TAN, TA1 ], [ TBN, TB0, TB1 ], [ TCN, TC0, TC1 ], [ TDN, TD0, TD1 ], [ TEN, TE0, TE1 ], [ TfN, Tf0, Tf1 ], [ TFN, TF0, TF1 ], [ TGN, TG0, TG1 ], [ THN, TH0, TH1 ], [ TIN, TI0, TI1 ], [ TJN, TJ0, TJ1 ], [ TKN, TKQ, TK ] ]




def test_write_read_json__bitcopy_04pos_0():
    write_sdc_tileset("./data/sdc/domain/tile/bitcopy_04pos_0.json", BITCOPY_04POS_0_TILES)
    assert read_sdc_tileset("./data/sdc/domain/tile/bitcopy_04pos_0.json") == BITCOPY_04POS_0_TILES

def test_write_read_json__bitcopy_04pos_1():
    write_sdc_tileset("./data/sdc/domain/tile/bitcopy_04pos_1.json", BITCOPY_04POS_1_TILES)
    assert read_sdc_tileset("./data/sdc/domain/tile/bitcopy_04pos_1.json") == BITCOPY_04POS_1_TILES



def test_write_read_json__bitcopy_11pos_0():
    write_sdc_tileset("./data/sdc/domain/tile/bitcopy_11pos_0.json", BITCOPY_11POS_0_TILES)
    assert read_sdc_tileset("./data/sdc/domain/tile/bitcopy_11pos_0.json") == BITCOPY_11POS_0_TILES

def test_write_read_json__bitcopy_11pos_1():
    write_sdc_tileset("./data/sdc/domain/tile/bitcopy_11pos_1.json", BITCOPY_11POS_1_TILES)
    assert read_sdc_tileset("./data/sdc/domain/tile/bitcopy_11pos_1.json") == BITCOPY_11POS_1_TILES


