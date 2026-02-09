"""
==============================================================================
CHAPTER 11: ITERATORS, GENERATORS, AND COMPREHENSIONS
==============================================================================

LEARNING OBJECTIVES:
By the end of this chapter, you will be able to:
1. Understand the iterator protocol in Python
2. Create custom iterators with __iter__ and __next__
3. Write generator functions using yield
4. Use generator expressions for memory-efficient processing
5. Apply advanced comprehension patterns
6. Chain and combine iterators with itertools

==============================================================================
THEORY NOTES: THE ITERATOR PROTOCOL
==============================================================================

ITERATION is fundamental to Python. When you write:
    for item in collection:
        ...

Python calls:
    1. iter(collection) → gets an iterator object
    2. next(iterator) repeatedly → gets each item
    3. Stops when StopIteration is raised

AN ITERATOR must implement:
    __iter__() → returns the iterator (usually self)
    __next__() → returns next value or raises StopIteration

ITERABLE vs ITERATOR:
    - Iterable: object that CAN be iterated (has __iter__)
      Examples: list, str, dict, range, file
    
    - Iterator: object that IS iterating (has __next__)
      Created from iterables, maintains position

==============================================================================
THEORY NOTES: GENERATORS
==============================================================================

GENERATORS are a simple way to create iterators using functions.

GENERATOR FUNCTION:
    def count_up_to(n):
        i = 1
        while i <= n:
            yield i    # Pause and return value
            i += 1
    
    # Using it:
    for num in count_up_to(5):
        print(num)  # 1, 2, 3, 4, 5

HOW yield WORKS:
    - Function pauses at yield, returns value
    - On next(), resumes after yield
    - Maintains state between calls
    - Memory efficient: generates values on demand

GENERATOR EXPRESSION:
    # List comprehension (creates list immediately)
    squares_list = [x**2 for x in range(1000000)]  # Memory heavy!
    
    # Generator expression (creates values on demand)
    squares_gen = (x**2 for x in range(1000000))   # Memory light!

==============================================================================
WORKED EXAMPLES
==============================================================================
"""

from typing import Iterator, Generator
import itertools


def example_iteration_basics():
    """Demonstrates iteration fundamentals."""
    print("=== Iteration Basics ===\n")
    
    # What happens in a for loop
    numbers = [1, 2, 3]
    
    print("Manual iteration:")
    iterator = iter(numbers)
    print(f"  next(iterator) = {next(iterator)}")
    print(f"  next(iterator) = {next(iterator)}")
    print(f"  next(iterator) = {next(iterator)}")
    # next(iterator)  # Would raise StopIteration
    
    # Built-in iterables
    print("\nBuilt-in iterables:")
    print(f"  iter('abc') works: {list(iter('abc'))}")
    print(f"  iter([1,2,3]) works: {list(iter([1,2,3]))}")
    print(f"  iter(range(3)) works: {list(iter(range(3)))}")


class CountDown:
    """Custom iterator that counts down from n to 1."""
    
    def __init__(self, start: int):
        self.current = start
    
    def __iter__(self) -> 'CountDown':
        return self
    
    def __next__(self) -> int:
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1


def example_custom_iterator():
    """Demonstrates creating custom iterators."""
    print("=== Custom Iterator ===\n")
    
    countdown = CountDown(5)
    
    print("Countdown from 5:")
    for num in countdown:
        print(f"  {num}...")
    print("  Blastoff!")


def fibonacci_generator(limit: int) -> Generator[int, None, None]:
    """Generator that yields Fibonacci numbers up to limit."""
    a, b = 0, 1
    while a <= limit:
        yield a
        a, b = b, a + b


def example_generators():
    """Demonstrates generator functions."""
    print("=== Generator Functions ===\n")
    
    # Simple generator
    def count_up_to(n):
        print("  (Generator starting)")
        i = 1
        while i <= n:
            print(f"  (About to yield {i})")
            yield i
            print(f"  (Resumed after yield {i})")
            i += 1
        print("  (Generator finished)")
    
    print("Using generator with for loop:")
    for num in count_up_to(3):
        print(f"Got: {num}")
    
    print("\nFibonacci generator (up to 100):")
    fibs = list(fibonacci_generator(100))
    print(f"  {fibs}")


def example_generator_expressions():
    """Demonstrates generator expressions."""
    print("=== Generator Expressions ===\n")
    
    # Comparison with list comprehension
    import sys
    
    # List comprehension - creates entire list in memory
    list_comp = [x**2 for x in range(1000)]
    
    # Generator expression - creates values on demand
    gen_expr = (x**2 for x in range(1000))
    
    print("Memory comparison:")
    print(f"  List comprehension size: {sys.getsizeof(list_comp)} bytes")
    print(f"  Generator expression size: {sys.getsizeof(gen_expr)} bytes")
    
    # Using generator expression
    print("\nSum of squares using generator:")
    print(f"  sum(x**2 for x in range(10)) = {sum(x**2 for x in range(10))}")
    
    # Generator expressions in function calls
    print(f"  max(len(w) for w in ['cat', 'elephant', 'dog']) = "
          f"{max(len(w) for w in ['cat', 'elephant', 'dog'])}")


def example_advanced_comprehensions():
    """Demonstrates advanced comprehension patterns."""
    print("=== Advanced Comprehensions ===\n")
    
    # Nested list comprehension
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    flat = [num for row in matrix for num in row]
    print(f"Flatten matrix: {flat}")
    
    # List comprehension with conditional
    evens = [x for x in range(10) if x % 2 == 0]
    print(f"Evens: {evens}")
    
    # Conditional expression in comprehension
    labels = ['even' if x % 2 == 0 else 'odd' for x in range(5)]
    print(f"Labels: {labels}")
    
    # Dict comprehension
    squares = {x: x**2 for x in range(5)}
    print(f"Squares dict: {squares}")
    
    # Set comprehension
    first_letters = {word[0].lower() for word in ['Apple', 'Banana', 'Avocado']}
    print(f"First letters: {first_letters}")


def example_itertools():
    """Demonstrates itertools module."""
    print("=== itertools Module ===\n")
    
    # count - infinite counter
    counter = itertools.count(10, 2)
    print(f"count(10, 2): {[next(counter) for _ in range(5)]}")
    
    # cycle - infinite cycling
    cycler = itertools.cycle(['A', 'B', 'C'])
    print(f"cycle(['A','B','C']): {[next(cycler) for _ in range(7)]}")
    
    # repeat
    print(f"repeat('X', 5): {list(itertools.repeat('X', 5))}")
    
    # chain - concatenate iterables
    chained = itertools.chain([1, 2], [3, 4], [5])
    print(f"chain([1,2], [3,4], [5]): {list(chained)}")
    
    # combinations and permutations
    items = ['A', 'B', 'C']
    print(f"combinations({items}, 2): {list(itertools.combinations(items, 2))}")
    print(f"permutations({items}, 2): {list(itertools.permutations(items, 2))}")
    
    # groupby
    data = [('a', 1), ('a', 2), ('b', 3), ('b', 4)]
    for key, group in itertools.groupby(data, lambda x: x[0]):
        print(f"  Group '{key}': {list(group)}")


def example_practical_generators():
    """Shows practical use cases for generators."""
    print("=== Practical Generator Examples ===\n")
    
    # Reading large files line by line
    def read_lines(text):
        """Generator that yields lines from text."""
        for line in text.split('\n'):
            yield line.strip()
    
    sample_text = "Line 1\nLine 2\nLine 3"
    for line in read_lines(sample_text):
        print(f"  Processing: {line}")
    
    # Infinite ID generator
    def id_generator(prefix='ID'):
        """Generate unique IDs."""
        n = 1
        while True:
            yield f"{prefix}-{n:04d}"
            n += 1
    
    print("\nID Generator:")
    ids = id_generator("USER")
    for _ in range(3):
        print(f"  {next(ids)}")
    
    # Data pipeline with generators
    def numbers():
        for i in range(1, 11):
            yield i
    
    def squared(nums):
        for n in nums:
            yield n ** 2
    
    def filtered(nums, threshold):
        for n in nums:
            if n > threshold:
                yield n
    
    print("\nGenerator pipeline (nums > 25 after squaring 1-10):")
    pipeline = filtered(squared(numbers()), 25)
    print(f"  {list(pipeline)}")


"""
==============================================================================
PRACTICE PROBLEMS
==============================================================================
"""

def practice_1_range_clone():
    """
    EASY - Problem 1: Implement MyRange
    Create a class that works like range() - an iterator
    that yields integers from start to stop-1.
    """
    pass


def practice_2_prime_generator():
    """
    MEDIUM - Problem 2: Prime Number Generator
    Create a generator that yields prime numbers indefinitely.
    """
    pass


def practice_3_csv_reader():
    """
    HARD - Problem 3: Lazy CSV Reader
    Create a generator that reads a CSV file line by line,
    yielding dictionaries with column headers as keys.
    """
    pass


"""
==============================================================================
SOLUTIONS
==============================================================================
"""

def solution_1():
    class MyRange:
        def __init__(self, start, stop=None, step=1):
            if stop is None:
                self.start, self.stop = 0, start
            else:
                self.start, self.stop = start, stop
            self.step = step
            self.current = self.start
        
        def __iter__(self):
            return self
        
        def __next__(self):
            if self.step > 0 and self.current >= self.stop:
                raise StopIteration
            if self.step < 0 and self.current <= self.stop:
                raise StopIteration
            result = self.current
            self.current += self.step
            return result
    
    print(f"MyRange(5): {list(MyRange(5))}")
    print(f"MyRange(2, 8): {list(MyRange(2, 8))}")
    print(f"MyRange(0, 10, 2): {list(MyRange(0, 10, 2))}")


def solution_2():
    def is_prime(n):
        if n < 2:
            return False
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                return False
        return True
    
    def prime_generator():
        n = 2
        while True:
            if is_prime(n):
                yield n
            n += 1
    
    primes = prime_generator()
    first_ten = [next(primes) for _ in range(10)]
    print(f"First 10 primes: {first_ten}")


def solution_3():
    def lazy_csv_reader(text):
        lines = text.strip().split('\n')
        headers = lines[0].split(',')
        for line in lines[1:]:
            values = line.split(',')
            yield dict(zip(headers, values))
    
    csv_text = "name,age,city\nAlice,25,Boston\nBob,30,Seattle"
    for row in lazy_csv_reader(csv_text):
        print(f"  {row}")


"""
==============================================================================
MINI-PROJECT: DATA PROCESSING PIPELINE
==============================================================================
"""

def mini_project_pipeline():
    """Build a data processing pipeline using generators."""
    print("=" * 50)
    print("     DATA PROCESSING PIPELINE")
    print("=" * 50)
    
    # Sample data generator
    def generate_data(n):
        """Simulate data source."""
        import random
        for i in range(n):
            yield {
                'id': i,
                'value': random.randint(1, 100),
                'category': random.choice(['A', 'B', 'C'])
            }
    
    # Filter stage
    def filter_by_category(data, category):
        for item in data:
            if item['category'] == category:
                yield item
    
    # Transform stage
    def double_values(data):
        for item in data:
            item['value'] *= 2
            yield item
    
    # Aggregate stage
    def running_sum(data):
        total = 0
        for item in data:
            total += item['value']
            item['running_total'] = total
            yield item
    
    # Build pipeline
    data = generate_data(20)
    filtered = filter_by_category(data, 'A')
    transformed = double_values(filtered)
    aggregated = running_sum(transformed)
    
    print("\nProcessing data (category='A', doubled, with running sum):")
    for item in aggregated:
        print(f"  ID: {item['id']:2d}, Value: {item['value']:3d}, "
              f"Running: {item['running_total']:4d}")


"""
==============================================================================
CHAPTER SUMMARY
==============================================================================

Iterator Protocol:
- __iter__() returns iterator
- __next__() returns next value or raises StopIteration

Generators:
- Functions with yield instead of return
- Lazy evaluation - values on demand
- Memory efficient for large datasets

Generator Expressions:
- (expr for item in iterable if condition)
- Like list comprehension but lazy

itertools Module:
- count, cycle, repeat - infinite iterators
- chain, groupby - iterator utilities
- combinations, permutations - combinatorics

Best Practices:
- Use generators for large/infinite sequences
- Chain generators for data pipelines
- Prefer generator expressions over list comprehensions for large data

==============================================================================
"""

if __name__ == "__main__":
    print("=" * 70)
    print("CHAPTER 11: ITERATORS, GENERATORS, AND COMPREHENSIONS")
    print("=" * 70)
    print()
    
    example_iteration_basics()
    print()
    
    example_custom_iterator()
    print()
    
    example_generators()
    print()
    
    example_generator_expressions()
    print()
    
    example_advanced_comprehensions()
    print()
    
    example_itertools()
    print()
    
    example_practical_generators()
    print()
    
    print("=" * 70)
    print("Solutions: solution_1(), solution_2(), solution_3()")
    print("Mini-project: mini_project_pipeline()")
    print("=" * 70)
