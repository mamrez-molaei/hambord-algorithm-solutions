
from graph.image_colorfill_09 import image_colorfill


def test_example():
    image = [
        [1, 1, 1],
        [1, 1, 0],
        [1, 0, 1]
    ]

    result = image_colorfill(image, 1, 1, 2)

    assert result == [
        [2, 2, 2],
        [2, 2, 0],
        [2, 0, 1]
    ]


def test_single():
    image = [[1]]

    result = image_colorfill(image, 0, 0, 2)

    assert result == [[2]]


def test_same_color():
    image = [
        [1, 1],
        [1, 0]
    ]

    result = image_colorfill(image, 0, 0, 1)

    assert result == [
        [1, 1],
        [1, 0]
    ]


def test_all_cells_same_color():
    image = [
        [1, 1],
        [1, 1]
    ]

    result = image_colorfill(image, 0, 0, 2)

    assert result == [
        [2, 2],
        [2, 2]
    ]