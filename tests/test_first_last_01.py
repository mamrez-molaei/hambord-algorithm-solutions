from binary_search.first_last_01 import range_target
import pytest

def test_range_target():
    assert range_target([5, 7, 7, 8, 8, 10], 8) == [3, 4]
    assert range_target([5, 7, 7, 8, 8, 10], 6) == [-1, -1]
    assert range_target([], 0) == [-1, -1]
    assert range_target([5], 5) == [0, 0]
    assert range_target([4, 4, 4, 4], 4) == [0, 3]