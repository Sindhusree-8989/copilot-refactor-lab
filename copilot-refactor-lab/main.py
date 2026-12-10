def bubble_sort(items: list[int]) -> list[int]:
    """Sort a list of integers in ascending order using bubble sort.

    Args:
        items: The integers to sort.

    Returns:
        A new sorted list; the original list is not modified.
    """
    sorted_items = items.copy()

    end = len(sorted_items)
    while end > 1:
        last_swap = 0

        for i in range(end - 1):
            if sorted_items[i] > sorted_items[i + 1]:
                sorted_items[i], sorted_items[i + 1] = sorted_items[i + 1], sorted_items[i]
                last_swap = i + 1

        if last_swap == 0:
            break
        end = last_swap

    return sorted_items


def sum_of_squares(numbers: list[int]) -> int:
    """Return the sum of the squares of all integers in the numbers list.

    Args:
        numbers: The integers to square and sum.

    Returns:
        The sum of the squares, or 0 if numbers is empty.
    """
    return sum(number * number for number in numbers)