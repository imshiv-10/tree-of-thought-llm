"""
Fibonacci sequence generation utilities.
"""


def fibonacci(n: int) -> int:
    """
    Calculate the nth Fibonacci number (0-indexed).
    
    Args:
        n: The index of the Fibonacci number to calculate (n >= 0)
        
    Returns:
        The nth Fibonacci number
        
    Examples:
        >>> fibonacci(0)
        0
        >>> fibonacci(1)
        1
        >>> fibonacci(10)
        55
    """
    if n < 0:
        raise ValueError("n must be a non-negative integer")
    if n <= 1:
        return n
    
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def fibonacci_sequence(n: int) -> list[int]:
    """
    Generate the first n Fibonacci numbers.
    
    Args:
        n: The number of Fibonacci numbers to generate (n >= 0)
        
    Returns:
        A list of the first n Fibonacci numbers
        
    Examples:
        >>> fibonacci_sequence(10)
        [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    """
    if n < 0:
        raise ValueError("n must be a non-negative integer")
    if n == 0:
        return []
    
    sequence = [0]
    if n == 1:
        return sequence
    
    sequence.append(1)
    for _ in range(2, n):
        sequence.append(sequence[-1] + sequence[-2])
    return sequence


if __name__ == "__main__":
    # Demo
    print("First 15 Fibonacci numbers:")
    print(fibonacci_sequence(15))
    
    print("\nIndividual Fibonacci numbers:")
    for i in range(10):
        print(f"F({i}) = {fibonacci(i)}")
