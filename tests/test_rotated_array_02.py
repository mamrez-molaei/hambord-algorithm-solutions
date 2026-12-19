from binary_search.rotated_array_02 import search_rotated_array


def test_example_1():
    assert search_rotated_array([4, 5, 6, 7, 0, 1, 2], 0) == 4


def test_example_2():
    assert search_rotated_array([4, 5, 6, 7, 0, 1, 2], 3) == -1


def test_example_3():
    assert search_rotated_array([1], 0) == -1



def test_single_nums():
    assert search_rotated_array([1], 1) == 0


def test_empty_array():
    assert search_rotated_array([], 5) == -1