from graph.server_broken_11 import server_broken

def test_example_1():
    matrix = [
        [2, 1, 1],
        [1, 1, 0],
        [0, 1, 1]
    ]

    assert server_broken(matrix) == 4


def test_example_2():
    matrix = [
        [2, 1, 1],
        [0, 1, 1],
        [1, 0, 1]
    ]

    assert server_broken(matrix) == -1


def test_example_3():
    matrix = [[0, 2]]

    assert server_broken(matrix) == 0


def test_no_broken_servers():
    matrix = [
        [1, 1],
        [1, 1]
    ]

    assert server_broken(matrix) == -1