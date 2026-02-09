"""
==============================================================================
CHAPTER 13: PERFORMANCE, BIG-O NOTATION, AND PROFILING
==============================================================================

LEARNING OBJECTIVES:
By the end of this chapter, you will be able to:
1. Analyze algorithm complexity using Big-O notation
2. Identify common complexity classes
3. Profile Python code to find bottlenecks
4. Apply optimization techniques
5. Choose appropriate data structures for performance
6. Understand time/space tradeoffs

==============================================================================
THEORY NOTES: BIG-O NOTATION
==============================================================================

BIG-O describes how an algorithm's time/space grows with input size.

COMMON COMPLEXITY CLASSES (from fastest to slowest):

┌─────────────┬────────────────────┬─────────────────────────────────────────┐
│ Notation    │ Name               │ Example                                 │
├─────────────┼────────────────────┼─────────────────────────────────────────│
│ O(1)        │ Constant           │ Array index lookup                      │
│ O(log n)    │ Logarithmic        │ Binary search                           │
│ O(n)        │ Linear             │ Simple loop through array               │
│ O(n log n)  │ Linearithmic       │ Efficient sorting (merge, quick)        │
│ O(n²)       │ Quadratic          │ Nested loops, bubble sort               │
│ O(n³)       │ Cubic              │ Triple nested loops                     │
│ O(2ⁿ)       │ Exponential        │ Recursive Fibonacci (naive)             │
│ O(n!)       │ Factorial          │ Generating all permutations             │
└─────────────┴────────────────────┴─────────────────────────────────────────┘

GROWTH COMPARISON (for n = 1000):
    O(1)        = 1
    O(log n)    ≈ 10
    O(n)        = 1,000
    O(n log n)  ≈ 10,000
    O(n²)       = 1,000,000
    O(2ⁿ)       = astronomically large!

HOW TO DETERMINE BIG-O:
1. Count operations as a function of n
2. Drop constants: O(2n) → O(n)
3. Drop lower-order terms: O(n² + n) → O(n²)
4. Consider worst case (unless specified)

==============================================================================
THEORY NOTES: PYTHON DATA STRUCTURE COMPLEXITY
==============================================================================

LIST OPERATIONS:
    Operation           │ Average    │ Worst
    ───────────────────┼────────────┼────────
    Index access [i]   │ O(1)       │ O(1)
    Append             │ O(1)*      │ O(n)
    Insert at i        │ O(n)       │ O(n)
    Delete at i        │ O(n)       │ O(n)
    Search (x in list) │ O(n)       │ O(n)
    Sort               │ O(n log n) │ O(n log n)
    
    * Amortized constant time

DICT/SET OPERATIONS:
    Operation          │ Average    │ Worst
    ──────────────────┼────────────┼────────
    Lookup/Insert     │ O(1)       │ O(n)
    Delete            │ O(1)       │ O(n)
    
    (Worst case is rare - hash collision)

==============================================================================
WORKED EXAMPLES
==============================================================================
"""

import time
import cProfile
from functools import lru_cache


def example_complexity_comparison():
    """Demonstrates different complexity classes."""
    print("=== Complexity Comparison ===\n")
    
    # O(1) - Constant
    def constant_time(arr):
        """O(1) - Always same time regardless of input size."""
        return arr[0] if arr else None
    
    # O(n) - Linear
    def linear_time(arr):
        """O(n) - Time grows linearly with input."""
        total = 0
        for x in arr:
            total += x
        return total
    
    # O(n²) - Quadratic
    def quadratic_time(arr):
        """O(n²) - Nested loop, time grows quadratically."""
        count = 0
        for i in arr:
            for j in arr:
                count += 1
        return count
    
    # Compare execution
    sizes = [100, 1000, 10000]
    
    print("Timing comparisons:")
    for size in sizes:
        arr = list(range(size))
        
        # O(1)
        start = time.perf_counter()
        constant_time(arr)
        t1 = time.perf_counter() - start
        
        # O(n)
        start = time.perf_counter()
        linear_time(arr)
        t2 = time.perf_counter() - start
        
        # O(n²) - only for smaller sizes
        if size <= 1000:
            start = time.perf_counter()
            quadratic_time(arr)
            t3 = time.perf_counter() - start
            print(f"  n={size:5d}: O(1)={t1:.6f}s, O(n)={t2:.6f}s, O(n²)={t3:.6f}s")
        else:
            print(f"  n={size:5d}: O(1)={t1:.6f}s, O(n)={t2:.6f}s, O(n²)=skipped")


def example_search_comparison():
    """Compares linear vs binary search."""
    print("=== Search Algorithm Comparison ===\n")
    
    def linear_search(arr, target):
        """O(n) - Check each element."""
        for i, x in enumerate(arr):
            if x == target:
                return i
        return -1
    
    def binary_search(arr, target):
        """O(log n) - Requires sorted array."""
        left, right = 0, len(arr) - 1
        while left <= right:
            mid = (left + right) // 2
            if arr[mid] == target:
                return mid
            elif arr[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1
    
    # Compare
    n = 100000
    arr = list(range(n))
    target = n - 1  # Worst case for linear
    
    # Linear search
    start = time.perf_counter()
    linear_search(arr, target)
    linear_time = time.perf_counter() - start
    
    # Binary search
    start = time.perf_counter()
    binary_search(arr, target)
    binary_time = time.perf_counter() - start
    
    print(f"Searching for {target} in array of {n:,} elements:")
    print(f"  Linear search O(n):     {linear_time:.6f}s")
    print(f"  Binary search O(log n): {binary_time:.6f}s")
    print(f"  Speedup: {linear_time/binary_time:.1f}x faster")


def example_fibonacci_optimization():
    """Shows optimization through memoization."""
    print("=== Fibonacci Optimization ===\n")
    
    # O(2^n) - Exponential (very slow!)
    def fib_naive(n):
        if n <= 1:
            return n
        return fib_naive(n-1) + fib_naive(n-2)
    
    # O(n) - With memoization
    @lru_cache(maxsize=None)
    def fib_memoized(n):
        if n <= 1:
            return n
        return fib_memoized(n-1) + fib_memoized(n-2)
    
    # O(n) - Iterative
    def fib_iterative(n):
        if n <= 1:
            return n
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        return b
    
    # Compare (only small n for naive due to exponential time)
    print("Computing fib(30):")
    
    start = time.perf_counter()
    result = fib_naive(30)
    t1 = time.perf_counter() - start
    print(f"  Naive O(2^n):      {t1:.4f}s, result={result}")
    
    start = time.perf_counter()
    result = fib_memoized(30)
    t2 = time.perf_counter() - start
    print(f"  Memoized O(n):     {t2:.6f}s, result={result}")
    
    start = time.perf_counter()
    result = fib_iterative(30)
    t3 = time.perf_counter() - start
    print(f"  Iterative O(n):    {t3:.6f}s, result={result}")


def example_data_structure_choice():
    """Shows impact of data structure choice."""
    print("=== Data Structure Choice ===\n")
    
    n = 10000
    items = list(range(n))
    search_items = [n // 2, n - 1, n + 1]  # Middle, end, not found
    
    # List (O(n) search)
    item_list = items.copy()
    
    # Set (O(1) search)
    item_set = set(items)
    
    print(f"Searching in {n:,} items:")
    
    for target in search_items:
        # List search
        start = time.perf_counter()
        for _ in range(1000):
            _ = target in item_list
        list_time = time.perf_counter() - start
        
        # Set search
        start = time.perf_counter()
        for _ in range(1000):
            _ = target in item_set
        set_time = time.perf_counter() - start
        
        print(f"  Search for {target}: List={list_time:.4f}s, Set={set_time:.6f}s")


def example_profiling():
    """Demonstrates profiling code."""
    print("=== Code Profiling ===\n")
    
    def slow_function():
        """Function with performance issues."""
        result = []
        for i in range(1000):
            # Inefficient: string concatenation in loop
            s = ""
            for j in range(100):
                s += str(j)
            result.append(s)
        return result
    
    def fast_function():
        """Optimized version."""
        result = []
        for i in range(1000):
            # Efficient: join
            s = ''.join(str(j) for j in range(100))
            result.append(s)
        return result
    
    # Time comparison
    start = time.perf_counter()
    slow_function()
    slow_time = time.perf_counter() - start
    
    start = time.perf_counter()
    fast_function()
    fast_time = time.perf_counter() - start
    
    print(f"String building comparison:")
    print(f"  Slow (concatenation): {slow_time:.4f}s")
    print(f"  Fast (join):          {fast_time:.4f}s")
    print(f"  Speedup: {slow_time/fast_time:.1f}x")


"""
==============================================================================
PRACTICE PROBLEMS
==============================================================================
"""

def practice_1_analyze_complexity():
    """
    EASY - Problem 1: Analyze Complexity
    Determine the Big-O complexity of each function.
    """
    
    def func_a(n):
        return n * 2  # Complexity: ?
    
    def func_b(arr):
        for x in arr:
            print(x)  # Complexity: ?
    
    def func_c(arr):
        for x in arr:
            for y in arr:
                print(x, y)  # Complexity: ?
    
    def func_d(arr):
        for i in range(10):
            for x in arr:
                print(x)  # Complexity: ?


def practice_2_optimize_code():
    """
    MEDIUM - Problem 2: Optimize Code
    Improve the performance of this function.
    """
    def find_duplicates_slow(arr):
        duplicates = []
        for i in range(len(arr)):
            for j in range(i + 1, len(arr)):
                if arr[i] == arr[j] and arr[i] not in duplicates:
                    duplicates.append(arr[i])
        return duplicates


def practice_3_best_structure():
    """
    HARD - Problem 3: Choose Best Structure
    For each scenario, choose the best data structure and explain why.
    """
    pass


"""
==============================================================================
SOLUTIONS
==============================================================================
"""

def solution_1():
    print("Complexity Analysis:")
    print("  func_a: O(1) - constant time, simple arithmetic")
    print("  func_b: O(n) - single loop through array")
    print("  func_c: O(n²) - nested loops")
    print("  func_d: O(n) - outer loop is constant (10), inner is O(n)")


def solution_2():
    def find_duplicates_fast(arr):
        """O(n) using set."""
        seen = set()
        duplicates = set()
        for x in arr:
            if x in seen:
                duplicates.add(x)
            seen.add(x)
        return list(duplicates)
    
    # Compare
    import random
    arr = [random.randint(0, 100) for _ in range(1000)]
    
    def find_duplicates_slow(arr):
        duplicates = []
        for i in range(len(arr)):
            for j in range(i + 1, len(arr)):
                if arr[i] == arr[j] and arr[i] not in duplicates:
                    duplicates.append(arr[i])
        return duplicates
    
    start = time.perf_counter()
    find_duplicates_slow(arr)
    slow = time.perf_counter() - start
    
    start = time.perf_counter()
    find_duplicates_fast(arr)
    fast = time.perf_counter() - start
    
    print(f"Finding duplicates in 1000 items:")
    print(f"  Slow O(n²): {slow:.4f}s")
    print(f"  Fast O(n):  {fast:.6f}s")


def solution_3():
    print("Best Data Structure Choices:")
    print()
    print("1. Frequent lookups by key: DICT O(1)")
    print("   Example: User database by ID")
    print()
    print("2. Checking membership: SET O(1)")
    print("   Example: Is username taken?")
    print()
    print("3. Maintaining order with fast append: LIST O(1)")
    print("   Example: Event log")
    print()
    print("4. FIFO queue: collections.deque O(1)")
    print("   Example: Task queue")
    print()
    print("5. Priority queue: heapq O(log n)")
    print("   Example: Job scheduler")


"""
==============================================================================
MINI-PROJECT: PERFORMANCE ANALYZER
==============================================================================
"""

def mini_project_analyzer():
    """Tool to analyze and compare algorithm performance."""
    print("=" * 50)
    print("     PERFORMANCE ANALYZER")
    print("=" * 50)
    
    def measure(func, *args, iterations=100):
        """Measure function execution time."""
        start = time.perf_counter()
        for _ in range(iterations):
            func(*args)
        return (time.perf_counter() - start) / iterations
    
    # Define test functions
    def sum_loop(arr):
        total = 0
        for x in arr:
            total += x
        return total
    
    def sum_builtin(arr):
        return sum(arr)
    
    def sum_comprehension(arr):
        return sum(x for x in arr)
    
    # Run analysis
    print("\nComparing sum implementations:")
    
    sizes = [100, 1000, 10000]
    for size in sizes:
        arr = list(range(size))
        
        t1 = measure(sum_loop, arr)
        t2 = measure(sum_builtin, arr)
        t3 = measure(sum_comprehension, arr)
        
        print(f"\n  n = {size:5d}:")
        print(f"    Loop:          {t1*1000:.4f}ms")
        print(f"    Built-in sum:  {t2*1000:.4f}ms")
        print(f"    Comprehension: {t3*1000:.4f}ms")


"""
==============================================================================
CHAPTER SUMMARY
==============================================================================

Big-O Notation:
- Describes algorithm growth rate
- O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(2^n)
- Drop constants and lower-order terms

Optimization Techniques:
- Choose appropriate data structures
- Use memoization (@lru_cache)
- Prefer built-in functions (often C-optimized)
- Avoid string concatenation in loops

Data Structure Choice:
- Dict/Set for O(1) lookup
- List for ordered data with index access
- deque for O(1) append/pop from both ends

Profiling Tools:
- time module for simple timing
- cProfile for detailed profiling
- timeit module for benchmarking

==============================================================================
"""

if __name__ == "__main__":
    print("=" * 70)
    print("CHAPTER 13: PERFORMANCE, BIG-O, AND PROFILING")
    print("=" * 70)
    print()
    
    example_complexity_comparison()
    print()
    
    example_search_comparison()
    print()
    
    example_fibonacci_optimization()
    print()
    
    example_data_structure_choice()
    print()
    
    example_profiling()
    print()
    
    print("=" * 70)
    print("Solutions: solution_1(), solution_2(), solution_3()")
    print("Mini-project: mini_project_analyzer()")
    print("=" * 70)
