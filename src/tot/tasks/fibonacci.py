"""Fibonacci sequence generation task."""

from typing import List


def fibonacci(n: int) -> int:
    """Return the nth Fibonacci number (0-indexed).
    
    Args:
        n: The index of the Fibonacci number to compute.
        
    Returns:
        The nth Fibonacci number.
    """
    if n < 0:
        raise ValueError("n must be a non-negative integer")
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def fibonacci_sequence(n: int) -> List[int]:
    """Generate the first n Fibonacci numbers.
    
    Args:
        n: The number of Fibonacci numbers to generate.
        
    Returns:
        A list containing the first n Fibonacci numbers.
    """
    if n <= 0:
        return []
    if n == 1:
        return [0]
    
    sequence = [0, 1]
    for _ in range(2, n):
        sequence.append(sequence[-1] + sequence[-2])
    return sequence


def fibonacci_recursive(n: int) -> int:
    """Return the nth Fibonacci number using recursion (0-indexed).
    
    Note: This is less efficient than the iterative version for large n.
    
    Args:
        n: The index of the Fibonacci number to compute.
        
    Returns:
        The nth Fibonacci number.
    """
    if n < 0:
        raise ValueError("n must be a non-negative integer")
    if n <= 1:
        return n
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


if __name__ == "__main__":
    # Demo: Print first 20 Fibonacci numbers
    print("First 20 Fibonacci numbers:")
    print(fibonacci_sequence(20))
    
    # Demo: Get specific Fibonacci numbers
    print("\nSpecific Fibonacci numbers:")
    for i in [0, 1, 5, 10, 15, 20]:
        print(f"F({i}) = {fibonacci(i)}")
