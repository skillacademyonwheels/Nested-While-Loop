from typing import Tuple

def digits_only(n: int) -> str:
    """Return the decimal digits of n without sign (e.g., -1203 -> '1203')."""
    return str(abs(n))

def has_enough_digits(s: str, min_len: int = 4) -> bool:
    """Check if the digit string is at least min_len long (ignores leading zeros in intent, but keeps them in length)."""
    return len(s) >= min_len

def middle_two_indices(length: int) -> Tuple[int, int]:
    """
    Given the length of a digit string, return indices of the two 'middle' digits.
    - Even length L: return (L//2 - 1, L//2)
    - Odd  length L: return (L//2, L//2 + 1)  # center and its right neighbor (mirrors original code)
    """
    if length % 2 == 0:
        return length // 2 - 1, length // 2
    else:
        return length // 2, length // 2 + 1

def middle_two_digits(n: int) -> Tuple[int, int]:
    """
    Extract the two middle digits according to the rules above.
    Raises ValueError if the number has fewer than 4 digits.
    """
    s = digits_only(n)
    if not has_enough_digits(s, 4):
        raise ValueError("It's not a 4 or more digit number.")
    i, j = middle_two_indices(len(s))
    return int(s[i]), int(s[j])

def product_of_middle_two(n: int) -> int:
    """Return the product of the two middle digits (per the rule used in the original code)."""
    a, b = middle_two_digits(n)
    return a * b

def main() -> None:
    try:
        num = int(input("Enter the number: ").strip())
        a, b = middle_two_digits(num)
        prod = a * b
        print(f"\nProduct of Mid digits ({a}*{b}) = {prod}")
    except ValueError as e:
        print(f"\n{e}")

if __name__ == "__main__":
    main()
