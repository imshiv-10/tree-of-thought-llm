#!/usr/bin/env python3
"""
Fibonacci Sequence Generator

This module provides functions to generate Fibonacci numbers and sequences.
"""


def fibonacci(n):
    """
    Generate the nth Fibonacci number.
    
    Args:
        n (int): The position in the Fibonacci sequence (0-indexed)
        
    Returns:
        int: The nth Fibonacci number
        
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
    if n == 0:
        return 0
    if n == 1:
        return 1
    
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def fibonacci_sequence(count):
    """
    Generate a list of the first 'count' Fibonacci numbers.
    
    Args:
        count (int): Number of Fibonacci numbers to generate
        
    Returns:
        list: List of Fibonacci numbers
        
    Examples:
        >>> fibonacci_sequence(5)
        [0, 1, 1, 2, 3]
        >>> fibonacci_sequence(10)
        [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    """
    if count < 0:
        raise ValueError("count must be non-negative")
    if count == 0:
        return []
    if count == 1:
        return [0]
    if count == 2:
        return [0, 1]
    
    sequence = [0, 1]
    for _ in range(2, count):
        sequence.append(sequence[-1] + sequence[-2])
    return sequence


def fibonacci_up_to(max_value):
    """
    Generate all Fibonacci numbers up to (and including) max_value.
    
    Args:
        max_value (int): Maximum value for Fibonacci numbers
        
    Returns:
        list: List of Fibonacci numbers up to max_value
        
    Examples:
        >>> fibonacci_up_to(10)
        [0, 1, 1, 2, 3, 5, 8]
        >>> fibonacci_up_to(100)
        [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
    """
    if max_value < 0:
        return [0]
    
    sequence = [0, 1]
    while sequence[-1] + sequence[-2] <= max_value:
        sequence.append(sequence[-1] + sequence[-2])
    return sequence


if __name__ == '__main__':
    # Example usage
    print("First 10 Fibonacci numbers:")
    print(fibonacci_sequence(10))
    
    print("\nFibonacci numbers up to 100:")
    print(fibonacci_up_to(100))
    
    print("\nThe 20th Fibonacci number:")
    print(fibonacci(20))
    
    print("\nFirst 20 Fibonacci numbers:")
    for i in range(20):
        print(f"F({i}) = {fibonacci(i)}")
