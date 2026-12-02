import unittest
from io import StringIO

from tests.common import get_day_result


class TestSolutions2025(unittest.TestCase):
    year = 2025

    def test_y2025d01(self):
        assert get_day_result(self.year, 1) == (3, 6)

    def test_y2025d02(self):
        assert get_day_result(self.year, 2) == (1227775554, 4174379265)

    def test_y2025d03(self):
        assert get_day_result(self.year, 3) == (357, 3121910778619)

    def test_y2025d04(self):
        assert get_day_result(self.year, 4) == (13, 43)

    def test_y2025d05(self):
        assert get_day_result(self.year, 5) == (3, 14)

    def test_y2025d06(self):
        assert get_day_result(self.year, 6) == (4277556, 3263827)

    def test_y2025d07(self):
        assert get_day_result(self.year, 7) == (21, 40)

    def test_y2025d08(self):
        assert get_day_result(self.year, 8) == (40, 25272)

    def test_y2025d09(self):
        from adventofcode.y2025.d09 import Grid
        s = StringIO("""
                7,1
                11,1
                11,7
                9,7
                9,5
                2,5
                2,3
                7,3
                """)
        g = Grid()
        g.parse(s)

        assert g.contains_point((0, 0)) is False
        assert g.contains_point((1, 0)) is False
        assert g.contains_point((2, 0)) is False
        assert g.contains_point((3, 0)) is False
        assert g.contains_point((4, 0)) is False
        assert g.contains_point((5, 0)) is False
        assert g.contains_point((6, 0)) is False
        assert g.contains_point((7, 0)) is False
        assert g.contains_point((8, 0)) is False
        assert g.contains_point((9, 0)) is False
        assert g.contains_point((10, 0)) is False
        assert g.contains_point((11, 0)) is False
        assert g.contains_point((12, 0)) is False

        assert g.contains_point((0, 1)) is False
        assert g.contains_point((1, 1)) is False
        assert g.contains_point((2, 1)) is False
        assert g.contains_point((3, 1)) is False
        assert g.contains_point((4, 1)) is False
        assert g.contains_point((5, 1)) is False
        assert g.contains_point((6, 1)) is False
        assert g.contains_point((7, 1)) is True
        assert g.contains_point((8, 1)) is True
        assert g.contains_point((9, 1)) is True
        assert g.contains_point((10, 1)) is True
        assert g.contains_point((11, 1)) is True
        assert g.contains_point((12, 1)) is False

        assert g.contains_point((0, 2)) is False
        assert g.contains_point((1, 2)) is False
        assert g.contains_point((2, 2)) is False
        assert g.contains_point((3, 2)) is False
        assert g.contains_point((4, 2)) is False
        assert g.contains_point((5, 2)) is False
        assert g.contains_point((6, 2)) is False
        assert g.contains_point((7, 2)) is True
        assert g.contains_point((8, 2)) is True
        assert g.contains_point((9, 2)) is True
        assert g.contains_point((10, 2)) is True
        assert g.contains_point((11, 2)) is True
        assert g.contains_point((12, 2)) is False

        assert g.contains_point((0, 3)) is False
        assert g.contains_point((1, 3)) is False
        assert g.contains_point((2, 3)) is True
        assert g.contains_point((3, 3)) is True
        assert g.contains_point((4, 3)) is True
        assert g.contains_point((5, 3)) is True
        assert g.contains_point((6, 3)) is True
        assert g.contains_point((7, 3)) is True
        assert g.contains_point((8, 3)) is True
        assert g.contains_point((9, 3)) is True
        assert g.contains_point((10, 3)) is True
        assert g.contains_point((11, 3)) is True
        assert g.contains_point((12, 3)) is False

        assert g.contains_point((0, 4)) is False
        assert g.contains_point((1, 4)) is False
        assert g.contains_point((2, 4)) is True
        assert g.contains_point((3, 4)) is True
        assert g.contains_point((4, 4)) is True
        assert g.contains_point((5, 4)) is True
        assert g.contains_point((6, 4)) is True
        assert g.contains_point((7, 4)) is True
        assert g.contains_point((8, 4)) is True
        assert g.contains_point((9, 4)) is True
        assert g.contains_point((10, 4)) is True
        assert g.contains_point((11, 4)) is True
        assert g.contains_point((12, 4)) is False

        assert g.contains_point((0, 5)) is False
        assert g.contains_point((1, 5)) is False
        assert g.contains_point((2, 5)) is True
        assert g.contains_point((3, 5)) is True
        assert g.contains_point((4, 5)) is True
        assert g.contains_point((5, 5)) is True
        assert g.contains_point((6, 5)) is True
        assert g.contains_point((7, 5)) is True
        assert g.contains_point((8, 5)) is True
        assert g.contains_point((9, 5)) is True
        assert g.contains_point((10, 5)) is True
        assert g.contains_point((11, 5)) is True
        assert g.contains_point((12, 5)) is False

        assert g.contains_point((0, 6)) is False
        assert g.contains_point((1, 6)) is False
        assert g.contains_point((2, 6)) is False
        assert g.contains_point((3, 6)) is False
        assert g.contains_point((4, 6)) is False
        assert g.contains_point((5, 6)) is False
        assert g.contains_point((6, 6)) is False
        assert g.contains_point((7, 6)) is False
        assert g.contains_point((8, 6)) is False
        assert g.contains_point((9, 6)) is True
        assert g.contains_point((10, 6)) is True
        assert g.contains_point((11, 6)) is True
        assert g.contains_point((12, 6)) is False

        assert g.contains_point((0, 7)) is False
        assert g.contains_point((1, 7)) is False
        assert g.contains_point((2, 7)) is False
        assert g.contains_point((3, 7)) is False
        assert g.contains_point((4, 7)) is False
        assert g.contains_point((5, 7)) is False
        assert g.contains_point((6, 7)) is False
        assert g.contains_point((7, 7)) is False
        assert g.contains_point((8, 7)) is False
        assert g.contains_point((9, 7)) is True
        assert g.contains_point((10, 7)) is True
        assert g.contains_point((11, 7)) is True
        assert g.contains_point((12, 7)) is False

        assert g.contains_point((0, 8)) is False
        assert g.contains_point((1, 8)) is False
        assert g.contains_point((2, 8)) is False
        assert g.contains_point((3, 8)) is False
        assert g.contains_point((4, 8)) is False
        assert g.contains_point((5, 8)) is False
        assert g.contains_point((6, 8)) is False
        assert g.contains_point((7, 8)) is False
        assert g.contains_point((8, 8)) is False
        assert g.contains_point((9, 8)) is False
        assert g.contains_point((10, 8)) is False
        assert g.contains_point((11, 8)) is False
        assert g.contains_point((12, 8)) is False

        assert g.contains_vline((9, 3), (9, 5)) is True
        assert g.contains_vline((9, 3), (9, 7)) is True

        assert g.contains_hline((7, 1), (11, 1)) is True
        assert g.contains_hline((5, 1), (11, 1)) is False
        assert g.contains_hline((2, 3), (11, 3)) is True
        assert g.contains_hline((2, 3), (12, 3)) is False

        assert get_day_result(self.year, 9) == (50, 24)

    def test_y2025d10(self):
        assert get_day_result(self.year, 10) == (7, 33)

    def test_y2025d11(self):
        assert get_day_result(self.year, 11) == (5, 2)

    def test_y2025d12(self):
        # Have to carve out an exception here, because the third region from the
        # example input is actually not solvable in any reasonable amount of time.
        # So run the main processing function against the first two regions only.
        from adventofcode.y2025.d12 import check_fit
        shapes = (
                ((1, 1, 1), (1, 1, 0), (1, 1, 0)),
                ((1, 1, 1), (1, 1, 0), (0, 1, 1)),
                ((0, 1, 1), (1, 1, 1), (1, 1, 0)),
                ((1, 1, 0), (1, 1, 1), (1, 1, 0)),
                ((1, 1, 1), (1, 0, 0), (1, 1, 1)),
                ((1, 1, 1), (0, 1, 0), (1, 1, 1)),
                )
        assert check_fit(shapes, (4, 4, (0, 0, 0, 0, 2, 0))) is True
        assert check_fit(shapes, (12, 5, (1, 0, 1, 0, 2, 2))) is True
