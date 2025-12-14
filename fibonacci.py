"""Fibonacci sequence generation."""


def fibonacci(n: int) -> int:
    """Return the nth Fibonacci number (0-indexed).
    
    Args:
        n: The index in the Fibonacci sequence (0-indexed)
        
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
        raise ValueError("n must be non-negative")
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def fibonacci_sequence(n: int) -> list[int]:
    """Generate the first n Fibonacci numbers.
    
    Args:
        n: How many Fibonacci numbers to generate
        
    Returns:
        A list of the first n Fibonacci numbers
        
    Examples:
        >>> fibonacci_sequence(10)
        [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    """
    if n <= 0:
        return []
    if n == 1:
        return [0]
    
    result = [0, 1]
    for _ in range(2, n):
        result.append(result[-1] + result[-2])
    return result


if __name__ == "__main__":
    # Demo
    print("First 20 Fibonacci numbers:")
    print(fibonacci_sequence(20))
    
    print("\nIndividual lookups:")
    for i in [0, 1, 5, 10, 20]:
        print(f"fibonacci({i}) = {fibonacci(i)}")
