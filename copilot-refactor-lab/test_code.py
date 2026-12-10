import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("items", "expected"),
    [
        ([3, 1, 2], [1, 2, 3]),
        ([1, 2, 3], [1, 2, 3]),
        ([3, 2, 1], [1, 2, 3]),
        ([], []),
        ([4], [4]),
        ([0, -2, 5, -1], [-2, -1, 0, 5]),
        ([2, 2, 1, 2, 1], [1, 1, 2, 2, 2]),
    ],
)
def test_bubble_sort(items: list[int], expected: list[int]) -> None:
    assert bubble_sort(items) == expected


def test_bubble_sort_does_not_modify_input() -> None:
    items = [3, 1, 2]

    bubble_sort(items)

    assert items == [3, 1, 2]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3], 14),
        ([], 0),
        ([4], 16),
        ([0, -2, 3], 13),
        ([2, 2, 2], 12),
    ],
)
def test_sum_of_squares(numbers: list[int], expected: int) -> None:
    assert sum_of_squares(numbers) == expected
