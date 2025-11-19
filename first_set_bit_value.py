def first_set_bit_value(n: int) -> int:
    """Return the value of the rightmost set bit of n.
    Example: 12 (1100) -> 4. If n == 0, return 0.
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    if n == 0:
        return 0
    return n & -n

if __name__ == "__main__":
    try:
        s = input("Enter a non-negative integer: ")
        n = int(s)
        if n < 0:
            print("Please enter a non-negative integer.")
        else:
            print("Rightmost set bit value =", first_set_bit_value(n))
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
