from dynamic_programming.thief_house_05 import house_thief
import pytest

def test_normal_case():
    assert house_thief([2, 7, 9, 3, 1]) == [0, 2, 4]

def test_empty_list():
    assert house_thief([]) == []


def test_single_house():
    assert house_thief([5]) == [0]


def test_two_houses():
    assert house_thief([2, 7]) == [1]

