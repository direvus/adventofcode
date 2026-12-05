import unittest

from tests.common import get_day_result


class TestSolutions2026(unittest.TestCase):
    year = 2026

    def test_y2026d01(self):
        assert get_day_result(self.year, 1) == (186276, 193050)

    def test_y2026d02(self):
        assert get_day_result(self.year, 2) == (37, 55)

    def test_y2026d03(self):
        assert get_day_result(self.year, 3) == (1, 5)

    def test_y2026d04(self):
        assert get_day_result(self.year, 4) == (16, 0)
