"""
Fibonacci Sequence in Python
=============================

The Fibonacci sequence is a series of numbers where each number is the sum of the 
two preceding ones. It typically starts with 0 and 1.

Sequence: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, ...

Mathematical definition:
F(0) = 0
F(1) = 1
F(n) = F(n-1) + F(n-2) for n > 1
"""


# Method 1: Recursive Approach (Simple but inefficient for large n)
def fibonacci_recursive(n):
    """
    Calculate the nth Fibonacci number using recursion.
    
    Pros: Simple and intuitive
    Cons: Very slow for large n (exponential time complexity O(2^n))
    
    Args:
        n: The position in the Fibonacci sequence (0-indexed)
    
    Returns:
        The nth Fibonacci number
    """
    if n <= 1:
        return n
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


# Method 2: Iterative Approach (Efficient)
def fibonacci_iterative(n):
    """
    Calculate the nth Fibonacci number using iteration.
    
    Pros: Fast and memory efficient (O(n) time, O(1) space)
    Cons: None - this is the recommended approach for single values
    
    Args:
        n: The position in the Fibonacci sequence (0-indexed)
    
    Returns:
        The nth Fibonacci number
    """
    if n <= 1:
        return n
    
    # Start with the first two numbers
    prev, curr = 0, 1
    
    # Calculate each subsequent number
    for _ in range(2, n + 1):
        prev, curr = curr, prev + curr
    
    return curr


# Method 3: Using Memoization (Optimized Recursive)
def fibonacci_memoized(n, memo={}):
    """
    Calculate the nth Fibonacci number using recursion with memoization.
    
    Pros: Fast (O(n) time) and still uses recursion
    Cons: Uses extra memory for the cache
    
    Args:
        n: The position in the Fibonacci sequence (0-indexed)
        memo: Cache dictionary for storing computed values
    
    Returns:
        The nth Fibonacci number
    """
    if n in memo:
        return memo[n]
    
    if n <= 1:
        return n
    
    memo[n] = fibonacci_memoized(n - 1, memo) + fibonacci_memoized(n - 2, memo)
    return memo[n]


# Method 4: Generator (For generating sequence)
def fibonacci_generator(limit):
    """
    Generate Fibonacci numbers up to a limit.
    
    Pros: Memory efficient, can generate infinite sequences
    Cons: Need to iterate to get specific values
    
    Args:
        limit: Number of Fibonacci numbers to generate
    
    Yields:
        The next Fibonacci number in the sequence
    """
    a, b = 0, 1
    count = 0
    while count < limit:
        yield a
        a, b = b, a + b
        count += 1


# Method 5: Get Sequence (Returns list)
def fibonacci_sequence(n):
    """
    Generate a list of the first n Fibonacci numbers.
    
    Args:
        n: Number of Fibonacci numbers to generate
    
    Returns:
        List of the first n Fibonacci numbers
    """
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    
    sequence = [0, 1]
    for i in range(2, n):
        sequence.append(sequence[i-1] + sequence[i-2])
    
    return sequence


# Demonstration and Examples
if __name__ == "__main__":
    print("=" * 60)
    print("FIBONACCI SEQUENCE DEMONSTRATION")
    print("=" * 60)
    
    # Example 1: Calculate specific Fibonacci numbers
    print("\n1. Calculate specific Fibonacci numbers:")
    n = 10
    print(f"   F({n}) using recursive: {fibonacci_recursive(n)}")
    print(f"   F({n}) using iterative: {fibonacci_iterative(n)}")
    print(f"   F({n}) using memoized: {fibonacci_memoized(n)}")
    
    # Example 2: Generate a sequence
    print("\n2. First 15 Fibonacci numbers:")
    print(f"   {fibonacci_sequence(15)}")
    
    # Example 3: Using generator
    print("\n3. Generate first 12 numbers using generator:")
    fib_gen = fibonacci_generator(12)
    print(f"   {list(fib_gen)}")
    
    # Example 4: Larger numbers (showing efficiency)
    print("\n4. Calculating larger Fibonacci numbers:")
    n = 30
    print(f"   F({n}) = {fibonacci_iterative(n)}")
    
    n = 50
    print(f"   F({n}) = {fibonacci_iterative(n)}")
    
    # Example 5: Real-world pattern - sum of even Fibonacci numbers
    print("\n5. Sum of even Fibonacci numbers below 100:")
    fib_sequence = fibonacci_sequence(15)
    even_sum = sum(num for num in fib_sequence if num % 2 == 0 and num < 100)
    print(f"   Even numbers: {[num for num in fib_sequence if num % 2 == 0 and num < 100]}")
    print(f"   Sum: {even_sum}")
    
    print("\n" + "=" * 60)
    print("KEY TAKEAWAYS:")
    print("=" * 60)
    print("• Use ITERATIVE approach for single values (fastest)")
    print("• Use GENERATOR for sequences (memory efficient)")
    print("• AVOID plain recursion for n > 30 (too slow)")
    print("• Use MEMOIZATION if you need recursion with performance")
    print("=" * 60)
