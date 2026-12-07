def calculate_average(numbers):
    """Return the arithmetic mean of a sequence of numbers.

    Args:
        numbers: A sized iterable of numeric values (e.g. a list or tuple).

    Returns:
        The average of ``numbers`` as a float, or ``0.0`` if ``numbers``
        is empty or ``None``.
    """
    if not numbers:
        return 0.0
    total = 0
    for num in numbers:
        total += num
    return total / len(numbers)


def get_user_name(user):
    """Return the user's name in uppercase.

    Args:
        user: A dict-like object that may contain a ``"name"`` key.

    Returns:
        The value of ``user["name"]`` converted to uppercase, or an empty
        string if ``user`` is empty or ``None``, the key is missing, or the
        name is not a string.
    """
    if not user:
        return ""
    name = user.get("name")
    if not isinstance(name, str):
        return ""
    return name.upper()
