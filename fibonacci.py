"""Fibonacci sequence implementations."""


def fibonacci(n: int) -> int:
    """Return the nth Fibonacci number (0-indexed).
    
    Args:
        n: The index of the Fibonacci number to return.
        
    Returns:
        The nth Fibonacci number.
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
        n: The number of Fibonacci numbers to generate.
        
    Returns:
        A list of the first n Fibonacci numbers.
    """
    if n <= 0:
        return []
    if n == 1:
        return [0]
    
    sequence = [0, 1]
    for _ in range(2, n):
        sequence.append(sequence[-1] + sequence[-2])
    return sequence


if __name__ == "__main__":
    # Print first 20 Fibonacci numbers
    print("First 20 Fibonacci numbers:")
    print(fibonacci_sequence(20))
    
    # Print individual Fibonacci numbers
    print("\nIndividual lookups:")
    for i in range(10):
        print(f"fibonacci({i}) = {fibonacci(i)}")
