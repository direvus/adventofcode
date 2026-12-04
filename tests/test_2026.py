import unittest

from tests.common import get_day_result


class TestSolutions2026(unittest.TestCase):
    year = 2026

    def test_y2026d01(self):
        assert get_day_result(self.year, 1) == (186276, 193050)

    def test_y2026d02(self):
        assert get_day_result(self.year, 2) == (37, 55)

    def test_y2026d03():
        assert get_day_result(self.year, 3) == (0, 0)
