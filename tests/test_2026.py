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
        from adventofcode.y2026.d04 import count_instructions
        assert get_day_result(self.year, 4) == (16, 29)
        assert count_instructions(
                'rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o'
                '????????r??v?r') == 16

    def test_y2026d05(self):
        assert get_day_result(self.year, 5) == (4268, 35332647)

    def test_y2026d06(self):
        assert get_day_result(self.year, 6) == (6, (12, 22))

    def test_y2026d07(self):
        assert get_day_result(self.year, 7) == ('10185,13797', None)

    def test_y2026d08(self):
        assert get_day_result(self.year, 8) == ('dceacbed', 'edebcaac')

    def test_y2026d09(self):
        assert get_day_result(self.year, 9) == (1853455, 2663193)

    def test_y2026d10(self):
        assert get_day_result(self.year, 10) == (48384, 11424)

    def test_y2026d11(self):
        assert get_day_result(self.year, 11) == (3545, 40)

    def test_y2026d12(self):
        assert get_day_result(self.year, 12) == (0, 0)
