from dynamic_programming.uniq_path_07 import unique_paths_count


def test_example_1():
    grid = [
        [0, 0, 0],
        [0, 1, 0],
        [0, 0, 0]
    ]

    assert unique_paths_count(grid) == 2



def test_example_2():
    grid = [
        [0, 1],
        [0, 0]
    ]

    assert unique_paths_count(grid) == 1



def test_blocked_star_cell():
    grid = [
        [1, 0],
        [0, 0]
    ]

    assert unique_paths_count(grid) == 0



def test_blocked_destination():
    grid = [
        [0, 0],
        [0, 1]
    ]

    assert unique_paths_count(grid) == 0