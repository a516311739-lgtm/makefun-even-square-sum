"""Sum of squares of even numbers up to n."""


def sum_even_squares(n):
    """Return 2**2 + 4**2 + ... + (largest even <= n)**2 exactly.

    Closed form: with m = n // 2, the sum is 4 * m * (m + 1) * (2 * m + 1) // 6.
    Works for very large n (exact integer arithmetic).
    """
    m = n // 2
    return 4 * m * (m + 1) * (2 * m + 1) // 6
