"""
Fibonacci Sequence Implementation

This module provides multiple ways to generate Fibonacci sequences:
- Iterative approach
- Recursive approach
- Generator approach
- Memoized recursive approach
"""

def fibonacci_iterative(n):
    """
    Generate the first n Fibonacci numbers using iteration.
    
    Args:
        n (int): Number of Fibonacci numbers to generate
        
    Returns:
        list: List of the first n Fibonacci numbers
        
    Example:
        >>> fibonacci_iterative(10)
        [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    """
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    
    fib_sequence = [0, 1]
    for i in range(2, n):
        fib_sequence.append(fib_sequence[-1] + fib_sequence[-2])
    
    return fib_sequence


def fibonacci_recursive(n):
    """
    Calculate the nth Fibonacci number using recursion.
    Note: This is inefficient for large n due to repeated calculations.
    
    Args:
        n (int): The position in the Fibonacci sequence (0-indexed)
        
    Returns:
        int: The nth Fibonacci number
        
    Example:
        >>> fibonacci_recursive(10)
        55
    """
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


def fibonacci_memoized(n, memo={}):
    """
    Calculate the nth Fibonacci number using memoization for efficiency.
    
    Args:
        n (int): The position in the Fibonacci sequence (0-indexed)
        memo (dict): Dictionary to store previously calculated values
        
    Returns:
        int: The nth Fibonacci number
        
    Example:
        >>> fibonacci_memoized(50)
        12586269025
    """
    if n in memo:
        return memo[n]
    
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    
    memo[n] = fibonacci_memoized(n - 1, memo) + fibonacci_memoized(n - 2, memo)
    return memo[n]


def fibonacci_generator(n):
    """
    Generate Fibonacci numbers using a generator (memory efficient).
    
    Args:
        n (int): Number of Fibonacci numbers to generate
        
    Yields:
        int: Next Fibonacci number in the sequence
        
    Example:
        >>> list(fibonacci_generator(10))
        [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    """
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b


def fibonacci_nth(n):
    """
    Get the nth Fibonacci number efficiently using iteration.
    
    Args:
        n (int): The position in the Fibonacci sequence (0-indexed)
        
    Returns:
        int: The nth Fibonacci number
        
    Example:
        >>> fibonacci_nth(10)
        55
    """
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    
    return b


def main():
    """Demonstrate different Fibonacci implementations."""
    print("=" * 60)
    print("Fibonacci Sequence Implementations")
    print("=" * 60)
    
    n = 15
    
    print(f"\n1. First {n} Fibonacci numbers (Iterative):")
    print(fibonacci_iterative(n))
    
    print(f"\n2. First {n} Fibonacci numbers (Generator):")
    print(list(fibonacci_generator(n)))
    
    print(f"\n3. The {n}th Fibonacci number (Iterative):")
    print(f"   fibonacci_nth({n}) = {fibonacci_nth(n)}")
    
    print(f"\n4. The {n}th Fibonacci number (Recursive):")
    print(f"   fibonacci_recursive({n}) = {fibonacci_recursive(n)}")
    
    print(f"\n5. The 50th Fibonacci number (Memoized - efficient for large n):")
    print(f"   fibonacci_memoized(50) = {fibonacci_memoized(50)}")
    
    print("\n6. Fibonacci sequence up to 100:")
    print(f"   First 20 numbers: {fibonacci_iterative(20)}")
    
    print("\n" + "=" * 60)


if __name__ == "__main__":
    main()
