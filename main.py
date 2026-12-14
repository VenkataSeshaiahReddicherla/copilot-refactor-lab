def bubble_sort(values):
    """Return a sorted copy of a sequence using bubble sort.

    Args:
        values: An iterable of mutually comparable values.

    Returns:
        A new list containing the values in ascending order.

    Note:
        The original iterable is not modified.
    """
    values = values.copy()

    for i in range(len(values)):
        swapped = False

        for j in range(len(values) - i - 1):
            if values[j] > values[j + 1]:
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True

        if not swapped:
            break

    return values


def sum_of_squares(numbers):
    """Return the sum of the squares of the given numbers.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of each number multiplied by itself.
    """
    return sum(n * n for n in numbers)
