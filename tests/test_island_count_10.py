from graph.island_count_10 import island_count

def test_example_1():
    matrix = [
        [1, 1, 1, 1, 0],
        [1, 1, 0, 1, 0],
        [1, 1, 0, 0, 0],
        [0, 0, 0, 0, 0]
    ]

    assert island_count(matrix) == 1


def test_example_2():
    matrix = [
        [1, 1, 0, 0, 0],
        [1, 1, 0, 0, 0],
        [0, 0, 1, 0, 0],
        [0, 0, 0, 1, 1]
    ]

    assert island_count(matrix) == 3


def test_all_water():
    matrix = [
        [0, 0],
        [0, 0]
    ]

    assert island_count(matrix) == 0


def test_separate_islands():
    matrix = [
        [1, 0],
        [0, 1]
    ]

    assert island_count(matrix) == 2