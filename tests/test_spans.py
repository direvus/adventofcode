import unittest

from adventofcode import spans


class TestSpans(unittest.TestCase):
    def test_simplify_spans(self):
        assert spans.simplify_spans({(1, 3), (2, 4)}) == {(1, 4)}
        assert spans.simplify_spans({(1, 3), (7, 9)}) == {(1, 3), (7, 9)}
        assert spans.simplify_spans({(1, 8), (6, 7)}) == {(1, 8)}
        assert spans.simplify_spans({(1, 8), (1, 5)}) == {(1, 8)}
        assert spans.simplify_spans({(9, 9), (10, 10)}) == {(9, 10)}

    def test_subtract_span(self):
        assert spans.subtract_span((1, 3), (5, 7)) == {(1, 3)}
        assert spans.subtract_span((1, 7), (5, 6)) == {(1, 4), (7, 7)}
        assert spans.subtract_span((1, 7), (6, 7)) == {(1, 5)}
        assert spans.subtract_span((3, 5), (1, 7)) == set()
        assert spans.subtract_span((3, 7), (1, 3)) == {(4, 7)}

    def test_subtract_spans(self):
        assert spans.subtract_spans((1, 7), {(1, 1), (3, 5)}) == {(2, 2), (6, 7)}


class TestLinkedSpanSet(unittest.TestCase):
    def test_init(self):
        ss = spans.LinkedSpanSet()
        assert bool(ss) is False
        assert len(ss) == 0

    def test_add_span(self):
        ss = spans.LinkedSpanSet()

        # Add to an empty list
        ss.add_span((1, 4))
        assert bool(ss)
        assert len(ss) == 1
        values = [x for x in ss.spans]
        assert values == [(1, 4)]

        # Add disjoint span to end
        ss.add_span((10, 17))
        assert len(ss) == 2
        values = [x for x in ss.spans]
        assert values == [(1, 4), (10, 17)]

        # Add disjoint span between two existing spans
        ss.add_span((6, 7))
        assert len(ss) == 3
        values = [x for x in ss.spans]
        assert values == [(1, 4), (6, 7), (10, 17)]

        # Add disjoint span before existing spans
        ss.add_span((-1, -6))
        assert len(ss) == 4
        values = [x for x in ss.spans]
        assert values == [(-6, -1), (1, 4), (6, 7), (10, 17)]

        # Merge with a single adjacent span
        ss.add_span((8, 8))
        assert len(ss) == 4
        values = [x for x in ss.spans]
        assert values == [(-6, -1), (1, 4), (6, 8), (10, 17)]

        # Merge with multiple spans
        ss.add_span((2, 9))
        assert len(ss) == 2
        values = [x for x in ss.spans]
        assert values == [(-6, -1), (1, 17)]

        # Merge across all spans
        ss.add_span((-15, 500))
        assert len(ss) == 1
        values = [x for x in ss.spans]
        assert values == [(-15, 500)]

    def test_clamp_high(self):
        ss = spans.LinkedSpanSet([(4, 6), (8, 12), (14, 24)])

        # Clamp last node without changing length
        ss.clamp_high(22)
        assert len(ss) == 3
        values = [x for x in ss.spans]
        assert values == [(4, 6), (8, 12), (14, 22)]

        # Clamp between two nodes
        ss.clamp_high(13)
        assert len(ss) == 2
        values = [x for x in ss.spans]
        assert values == [(4, 6), (8, 12)]

        # Clamp all nodes away
        ss.clamp_high(-1)
        assert len(ss) == 0

    def test_clamp_low(self):
        ss = spans.LinkedSpanSet([(4, 6), (8, 12), (14, 24)])

        # Clamp first node without changing length
        ss.clamp_low(5)
        assert len(ss) == 3
        values = [x for x in ss.spans]
        assert values == [(5, 6), (8, 12), (14, 24)]

        # Clamp between two nodes
        ss.clamp_low(8)
        assert len(ss) == 2
        values = [x for x in ss.spans]
        assert values == [(8, 12), (14, 24)]

        # Clamp all nodes away
        ss.clamp_low(25)
        assert len(ss) == 0
