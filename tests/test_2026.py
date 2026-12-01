from tests.common import get_day_result


YEAR = 2026


def test_y2026d01():
    assert get_day_result(YEAR, 1) == (0, 0)
