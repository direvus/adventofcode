import unittest

from tests.common import get_day_result


class TestSolutions2017(unittest.TestCase):
    year = 2017

    def test_y2017d01(self):
        assert get_day_result(self.year, 1) == (5, 2)

    def test_y2017d02(self):
        assert get_day_result(self.year, 2) == (18, 9)

    def test_y2017d03(self):
        from adventofcode.y2017.d03 import find_distance
        assert find_distance(1) == 0
        assert find_distance(12) == 3
        assert find_distance(23) == 2
        assert find_distance(1024) == 31

        assert get_day_result(self.year, 3) == (31, 1968)

    def test_y2017d04(self):
        assert get_day_result(self.year, 4) == (7, 5)

    def test_y2017d05(self):
        assert get_day_result(self.year, 5) == (5, 10)

    def test_y2017d06(self):
        assert get_day_result(self.year, 6) == (5, 4)

    def test_y2017d07(self):
        assert get_day_result(self.year, 7) == ('tknk', 60)

    def test_y2017d08(self):
        assert get_day_result(self.year, 8) == (1, 10)

    def test_y2017d09(self):
        from adventofcode.y2017.d09 import get_total_score, get_garbage_count
        assert get_total_score('{}') == 1
        assert get_total_score('{{{}}}') == 6
        assert get_total_score('{{},{}}') == 5
        assert get_total_score('{{{},{},{{}}}}') == 16
        assert get_total_score('{<a>,<a>,<a>,<a>}') == 1
        assert get_total_score('{{<ab>},{<ab>},{<ab>},{<ab>}}') == 9
        assert get_total_score('{{<!!>},{<!!>},{<!!>},{<!!>}}') == 9
        assert get_total_score('{{<a!>},{<a!>},{<a!>},{<ab>}}') == 3

        assert get_garbage_count('<>') == 0
        assert get_garbage_count('<random characters>') == 17
        assert get_garbage_count('<<<<>') == 3
        assert get_garbage_count('<{!>}>') == 2
        assert get_garbage_count('<!!>') == 0
        assert get_garbage_count('<!!!>>') == 0
        assert get_garbage_count('<{o"i!a,<{i<a>') == 10

        assert get_day_result(self.year, 9) == (3, 13)

    def test_y2017d10(self):
        from adventofcode.y2017.d10 import get_hash
        assert get_hash('') == 'a2582a3a0e66e6e86e3812dcb672a272'
        assert get_hash('AoC 2017') == '33efeb34ea91902bb2f59c9920caa6cd'
        assert get_hash('1,2,3') == '3efbe78a8d82f29979031a4aa0b16a9d'
        assert get_hash('1,2,4') == '63960835bcdc130f0b66d7ff4f6a5a8e'

        assert get_day_result(self.year, 10) == (12, '4a19451b02fb05416d73aea0ec8c00c0')

    def test_y2017d11(self):
        from adventofcode.y2017.d11 import get_path_distance
        assert get_path_distance('ne,ne,ne'.split(',')) == 3
        assert get_path_distance('ne,ne,sw,sw'.split(',')) == 0
        assert get_path_distance('ne,ne,s,s'.split(',')) == 2
        assert get_path_distance('se,sw,se,sw,sw'.split(',')) == 3
        assert get_day_result(self.year, 11) == (3, 3)

    def test_y2017d12(self):
        assert get_day_result(self.year, 12) == (6, 2)

    def test_y2017d13(self):
        assert get_day_result(self.year, 13) == (24, 10)

    def test_y2017d14(self):
        assert get_day_result(self.year, 14) == (8108, 1242)

    def test_y2017d15(self):
        from adventofcode.y2017.d15 import get_generators, match16
        a, b = get_generators(65, 8921)
        assert a.next() == 1092455
        assert b.next() == 430625591
        assert a.next() == 1181022009
        assert b.next() == 1233683848
        assert a.next() == 245556042
        assert b.next() == 1431495498
        assert a.next() == 1744312007
        assert b.next() == 137874439
        assert a.next() == 1352636452
        assert b.next() == 285222916

        assert match16(1092455, 430625591) is False
        assert match16(1181022009, 1233683848) is False
        assert match16(245556042, 1431495498) is True

        assert get_day_result(self.year, 15) == (588, 309)

    def test_y2017d16(self):
        assert get_day_result(self.year, 16) == ('baedc', 'abcde')

    def test_y2017d17(self):
        assert get_day_result(self.year, 17) == (638, 1222153)

    def test_y2017d18(self):
        assert get_day_result(self.year, 18) == (4, 3)

    def test_y2017d19(self):
        assert get_day_result(self.year, 19) == ('ABCDEF', 38)

    def test_y2017d20(self):
        assert get_day_result(self.year, 20) == (0, 2)

    def test_y2017d21(self):
        assert get_day_result(self.year, 21) == (12, 0)

    def test_y2017d22(self):
        assert get_day_result(self.year, 22) == (5587, 26)

    def test_y2017d23(self):
        assert get_day_result(self.year, 23) == (2, 903)

    def test_y2017d24(self):
        assert get_day_result(self.year, 24) == (31, 19)

    def test_y2017d25(self):
        assert get_day_result(self.year, 25) == (3, 0)
