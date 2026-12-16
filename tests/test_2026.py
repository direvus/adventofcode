import unittest

from tests.common import get_example_input_path, get_day_result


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
        from adventofcode.y2026.d12 import parse
        day = 12
        inpath = get_example_input_path(self.year, day)
        with open(inpath, 'r') as stream:
            rooms = parse(stream)
        expanded = rooms.expand_room('T')
        expect = (
                "9222992299t9tt9t9tt992229\n"
                "ttt9t222t29t2tt9t2ttttt9t\n"
                "t2ttt222t2t9t9tt9t9tt2ttt\n"
                "t9t299t222tt22ttt22tt9t29\n"
                "9tt9t292299tt299tt299tt9t\n"
                "92299922299229992229t9tt9\n"
                "222t2ttt9t222t2ttt9t9t2tt\n"
                "222t2t2ttt222t2t2tttt9t9t\n"
                "9t222t9t299t222t9t29tt22t\n"
                "292299tt9t292299tt9t9tt29\n"
                "92tt992tt9t9tt99229992tt9\n"
                "2929t2929t9t2tt222t22929t\n"
                "TTt2TTTt2Tt9t9t222t2TTt2T\n"
                "ttt29ttt29tt22t9t222ttt29\n"
                "99t9t99t9t9tt292922999t9t\n"
                "t9tt9t9tt9t9tt99229992229\n"
                "9t2tt9t2tt9t2tt222t2ttt9t\n"
                "t9t9tt9t9tt9t9t222t2t2ttt\n"
                "tt22ttt22ttt22t9t222t9t29\n"
                "9tt299tt299tt29292299tt9t\n"
                "9222992229t9tt992229t9tt9\n"
                "ttt9tttt9t9t2ttttt9t9t2tt\n"
                "t2tttt2tttt9t9tt2tttt9t9t\n"
                "t9t29t9t29tt22tt9t29tt22t\n"
                "9tt9t9tt9t9tt299tt9t9tt29")
        assert str(expanded) == expect

        assert get_day_result(self.year, day) == (0, 0)
