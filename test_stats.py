import pytest

import stats


def test_mean():
    assert stats.mean([2, 4, 6]) == 4


def test_median_odd():
    assert stats.median([3, 1, 2]) == 2


def test_median_even():
    assert stats.median([1, 2, 3, 4]) == 2.5


def test_variance():
    assert stats.variance([2, 4, 6]) == 4


def test_stddev():
    assert stats.stddev([2, 4, 6]) == 2


def test_mean_empty_raises():
    with pytest.raises(ValueError):
        stats.mean([])
