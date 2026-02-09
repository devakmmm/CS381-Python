"""
==============================================================================
CHAPTER 12: TESTING, DEBUGGING, AND COMMAND-LINE INTERFACES
==============================================================================

LEARNING OBJECTIVES:
By the end of this chapter, you will be able to:
1. Write unit tests with the unittest module
2. Use assert statements for debugging
3. Apply debugging strategies and use the debugger
4. Create command-line interfaces with argparse
5. Log program behavior with the logging module
6. Structure testable code

==============================================================================
THEORY NOTES: TESTING
==============================================================================

TESTING ensures your code works correctly.

TYPES OF TESTS:
- Unit tests: Test individual functions/methods
- Integration tests: Test components working together
- End-to-end tests: Test entire application flow

UNITTEST MODULE:
    import unittest
    
    class TestMyFunction(unittest.TestCase):
        def test_basic_case(self):
            result = my_function(2, 3)
            self.assertEqual(result, 5)
        
        def test_edge_case(self):
            result = my_function(0, 0)
            self.assertEqual(result, 0)
    
    if __name__ == '__main__':
        unittest.main()

COMMON ASSERTIONS:
    assertEqual(a, b)      # a == b
    assertNotEqual(a, b)   # a != b
    assertTrue(x)          # bool(x) is True
    assertFalse(x)         # bool(x) is False
    assertIsNone(x)        # x is None
    assertIn(a, b)         # a in b
    assertRaises(Error)    # raises specific exception

==============================================================================
THEORY NOTES: DEBUGGING
==============================================================================

DEBUGGING STRATEGIES:

1. PRINT DEBUGGING:
   print(f"DEBUG: variable = {variable}")

2. ASSERT STATEMENTS:
   assert condition, "Error message"
   # Raises AssertionError if condition is False

3. PDB (Python Debugger):
   import pdb; pdb.set_trace()  # Breakpoint
   # Or use breakpoint() in Python 3.7+

4. LOGGING (production-friendly):
   import logging
   logging.debug("Debug message")

PDB COMMANDS:
    n (next)     - Execute next line
    s (step)     - Step into function
    c (continue) - Continue to next breakpoint
    p variable   - Print variable value
    l (list)     - Show code context
    q (quit)     - Quit debugger

==============================================================================
THEORY NOTES: COMMAND-LINE INTERFACES
==============================================================================

ARGPARSE creates user-friendly CLI programs.

BASIC USAGE:
    import argparse
    
    parser = argparse.ArgumentParser(description='My program')
    parser.add_argument('input', help='Input file')
    parser.add_argument('-o', '--output', help='Output file')
    parser.add_argument('-v', '--verbose', action='store_true')
    parser.add_argument('-n', '--number', type=int, default=10)
    
    args = parser.parse_args()
    print(args.input, args.output, args.verbose, args.number)

RUNNING:
    python script.py input.txt -o output.txt -v -n 5

==============================================================================
WORKED EXAMPLES
==============================================================================
"""

import unittest
import logging
import argparse
import sys


# ===========================================================================
# Code to be tested
# ===========================================================================

def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


def divide(a: float, b: float) -> float:
    """Divide a by b. Raises ValueError if b is zero."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def factorial(n: int) -> int:
    """Calculate factorial of n."""
    if n < 0:
        raise ValueError("Factorial not defined for negative numbers")
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def is_palindrome(s: str) -> bool:
    """Check if string is a palindrome (ignoring case and spaces)."""
    cleaned = ''.join(c.lower() for c in s if c.isalnum())
    return cleaned == cleaned[::-1]


# ===========================================================================
# Unit Tests
# ===========================================================================

class TestMathFunctions(unittest.TestCase):
    """Unit tests for math functions."""
    
    def test_add_positive(self):
        """Test adding positive numbers."""
        self.assertEqual(add(2, 3), 5)
    
    def test_add_negative(self):
        """Test adding negative numbers."""
        self.assertEqual(add(-1, -1), -2)
    
    def test_add_zero(self):
        """Test adding zero."""
        self.assertEqual(add(5, 0), 5)
    
    def test_divide_normal(self):
        """Test normal division."""
        self.assertEqual(divide(10, 2), 5)
    
    def test_divide_float_result(self):
        """Test division with float result."""
        self.assertAlmostEqual(divide(10, 3), 3.333, places=3)
    
    def test_divide_by_zero(self):
        """Test that dividing by zero raises ValueError."""
        with self.assertRaises(ValueError):
            divide(10, 0)
    
    def test_factorial_base_cases(self):
        """Test factorial base cases."""
        self.assertEqual(factorial(0), 1)
        self.assertEqual(factorial(1), 1)
    
    def test_factorial_normal(self):
        """Test factorial of positive numbers."""
        self.assertEqual(factorial(5), 120)
    
    def test_factorial_negative(self):
        """Test that negative input raises ValueError."""
        with self.assertRaises(ValueError):
            factorial(-1)


class TestStringFunctions(unittest.TestCase):
    """Unit tests for string functions."""
    
    def test_palindrome_simple(self):
        """Test simple palindrome."""
        self.assertTrue(is_palindrome("racecar"))
    
    def test_palindrome_with_spaces(self):
        """Test palindrome with spaces."""
        self.assertTrue(is_palindrome("A man a plan a canal Panama"))
    
    def test_not_palindrome(self):
        """Test non-palindrome."""
        self.assertFalse(is_palindrome("hello"))
    
    def test_palindrome_empty(self):
        """Test empty string."""
        self.assertTrue(is_palindrome(""))


def run_tests():
    """Run all unit tests and display results."""
    print("=== Running Unit Tests ===\n")
    
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add test classes
    suite.addTests(loader.loadTestsFromTestCase(TestMathFunctions))
    suite.addTests(loader.loadTestsFromTestCase(TestStringFunctions))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(suite)


# ===========================================================================
# Debugging Examples
# ===========================================================================

def example_assert_statements():
    """Demonstrates using assert for debugging."""
    print("=== Assert Statements ===\n")
    
    def calculate_average(numbers):
        """Calculate average with assertions."""
        assert len(numbers) > 0, "Cannot calculate average of empty list"
        assert all(isinstance(n, (int, float)) for n in numbers), "All items must be numbers"
        return sum(numbers) / len(numbers)
    
    # This works
    result = calculate_average([1, 2, 3, 4, 5])
    print(f"Average of [1,2,3,4,5]: {result}")
    
    # This would fail
    try:
        calculate_average([])
    except AssertionError as e:
        print(f"AssertionError caught: {e}")


def example_logging():
    """Demonstrates the logging module."""
    print("=== Logging Module ===\n")
    
    # Configure logging
    logging.basicConfig(
        level=logging.DEBUG,
        format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%H:%M:%S'
    )
    
    logger = logging.getLogger(__name__)
    
    def process_data(data):
        """Function with logging."""
        logger.debug(f"Starting to process {len(data)} items")
        
        result = []
        for i, item in enumerate(data):
            logger.debug(f"Processing item {i}: {item}")
            result.append(item * 2)
        
        logger.info(f"Successfully processed {len(result)} items")
        return result
    
    # Demo
    data = [1, 2, 3]
    result = process_data(data)
    print(f"Result: {result}")
    
    # Different log levels
    print("\nLog levels:")
    logger.debug("DEBUG: Detailed information for debugging")
    logger.info("INFO: Confirmation that things work")
    logger.warning("WARNING: Something unexpected happened")
    logger.error("ERROR: A problem occurred")
    logger.critical("CRITICAL: Serious error")


# ===========================================================================
# Command-Line Interface
# ===========================================================================

def create_cli_parser():
    """Creates an argparse parser for demonstration."""
    parser = argparse.ArgumentParser(
        description='A demonstration CLI tool',
        epilog='Example: python script.py input.txt -o output.txt -v'
    )
    
    # Positional argument
    parser.add_argument(
        'input_file',
        help='Input file to process'
    )
    
    # Optional arguments
    parser.add_argument(
        '-o', '--output',
        help='Output file (default: stdout)'
    )
    
    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='Enable verbose output'
    )
    
    parser.add_argument(
        '-n', '--number',
        type=int,
        default=10,
        help='Number of items (default: 10)'
    )
    
    parser.add_argument(
        '--mode',
        choices=['fast', 'normal', 'thorough'],
        default='normal',
        help='Processing mode'
    )
    
    return parser


def example_cli():
    """Demonstrates argparse usage."""
    print("=== Command-Line Interface (argparse) ===\n")
    
    parser = create_cli_parser()
    
    # Show help
    print("Generated help message:")
    print("-" * 40)
    parser.print_help()
    print("-" * 40)
    
    # Simulate parsing
    print("\nSimulated parsing of: 'data.txt -o out.txt -v -n 5 --mode fast'")
    try:
        args = parser.parse_args(['data.txt', '-o', 'out.txt', '-v', '-n', '5', '--mode', 'fast'])
        print(f"  input_file: {args.input_file}")
        print(f"  output: {args.output}")
        print(f"  verbose: {args.verbose}")
        print(f"  number: {args.number}")
        print(f"  mode: {args.mode}")
    except SystemExit:
        pass


# ===========================================================================
# Practice Problems
# ===========================================================================

def practice_1_write_tests():
    """
    EASY - Problem 1: Write Tests
    Write unit tests for a function that finds the maximum
    value in a list. Test normal cases, edge cases, and errors.
    """
    pass


def practice_2_debuggable_code():
    """
    MEDIUM - Problem 2: Add Debugging
    Take a piece of code and add appropriate logging,
    assertions, and error handling.
    """
    pass


def practice_3_cli_calculator():
    """
    HARD - Problem 3: CLI Calculator
    Create a command-line calculator that takes an operation
    and numbers as arguments.
    """
    pass


# ===========================================================================
# Solutions
# ===========================================================================

def solution_1():
    def find_max(items):
        if not items:
            raise ValueError("Cannot find max of empty list")
        return max(items)
    
    class TestFindMax(unittest.TestCase):
        def test_normal(self):
            self.assertEqual(find_max([1, 5, 3]), 5)
        
        def test_single(self):
            self.assertEqual(find_max([42]), 42)
        
        def test_negative(self):
            self.assertEqual(find_max([-5, -2, -10]), -2)
        
        def test_empty(self):
            with self.assertRaises(ValueError):
                find_max([])
    
    suite = unittest.TestLoader().loadTestsFromTestCase(TestFindMax)
    unittest.TextTestRunner(verbosity=2).run(suite)


def solution_2():
    logger = logging.getLogger('solution2')
    
    def process_user_data(users):
        logger.info(f"Processing {len(users)} users")
        
        results = []
        for user in users:
            assert 'name' in user, "User must have 'name'"
            assert 'age' in user, "User must have 'age'"
            
            logger.debug(f"Processing user: {user['name']}")
            
            if user['age'] < 0:
                logger.warning(f"Invalid age for {user['name']}")
                continue
            
            results.append({
                'name': user['name'].upper(),
                'adult': user['age'] >= 18
            })
        
        logger.info(f"Successfully processed {len(results)} users")
        return results
    
    users = [
        {'name': 'Alice', 'age': 25},
        {'name': 'Bob', 'age': 17},
        {'name': 'Charlie', 'age': -5}
    ]
    
    print(f"Result: {process_user_data(users)}")


def solution_3():
    parser = argparse.ArgumentParser(description='CLI Calculator')
    parser.add_argument('operation', choices=['add', 'sub', 'mul', 'div'])
    parser.add_argument('numbers', nargs='+', type=float)
    
    def calculate(args):
        nums = args.numbers
        if args.operation == 'add':
            return sum(nums)
        elif args.operation == 'sub':
            result = nums[0]
            for n in nums[1:]:
                result -= n
            return result
        elif args.operation == 'mul':
            result = 1
            for n in nums:
                result *= n
            return result
        elif args.operation == 'div':
            result = nums[0]
            for n in nums[1:]:
                result /= n
            return result
    
    # Demo
    test_args = parser.parse_args(['add', '1', '2', '3'])
    print(f"add 1 2 3 = {calculate(test_args)}")
    
    test_args = parser.parse_args(['mul', '2', '3', '4'])
    print(f"mul 2 3 4 = {calculate(test_args)}")


"""
==============================================================================
MINI-PROJECT: TEST SUITE FOR A MODULE
==============================================================================
"""

def mini_project_test_suite():
    """Create a comprehensive test suite."""
    print("=" * 50)
    print("     COMPREHENSIVE TEST SUITE")
    print("=" * 50)
    
    # Module to test
    class StringUtils:
        @staticmethod
        def reverse(s):
            return s[::-1]
        
        @staticmethod
        def count_vowels(s):
            return sum(1 for c in s.lower() if c in 'aeiou')
        
        @staticmethod
        def capitalize_words(s):
            return ' '.join(w.capitalize() for w in s.split())
    
    # Test class
    class TestStringUtils(unittest.TestCase):
        def test_reverse_basic(self):
            self.assertEqual(StringUtils.reverse("hello"), "olleh")
        
        def test_reverse_empty(self):
            self.assertEqual(StringUtils.reverse(""), "")
        
        def test_count_vowels(self):
            self.assertEqual(StringUtils.count_vowels("hello"), 2)
        
        def test_count_vowels_none(self):
            self.assertEqual(StringUtils.count_vowels("xyz"), 0)
        
        def test_capitalize_words(self):
            self.assertEqual(
                StringUtils.capitalize_words("hello world"),
                "Hello World"
            )
    
    # Run tests
    suite = unittest.TestLoader().loadTestsFromTestCase(TestStringUtils)
    unittest.TextTestRunner(verbosity=2).run(suite)


"""
==============================================================================
CHAPTER SUMMARY
==============================================================================

Testing (unittest):
- TestCase class for test organization
- setUp/tearDown for test fixtures
- Assertions: assertEqual, assertTrue, assertRaises

Debugging:
- Print statements for quick debugging
- assert for runtime checks
- logging for production code
- pdb/breakpoint() for interactive debugging

CLI (argparse):
- ArgumentParser for creating interfaces
- add_argument for positional and optional args
- Automatic help generation

Best Practices:
- Write tests first (TDD)
- Test edge cases
- Use meaningful assertion messages
- Log at appropriate levels

==============================================================================
"""

if __name__ == "__main__":
    print("=" * 70)
    print("CHAPTER 12: TESTING, DEBUGGING, AND CLI")
    print("=" * 70)
    print()
    
    run_tests()
    print()
    
    example_assert_statements()
    print()
    
    example_cli()
    print()
    
    print("=" * 70)
    print("Solutions: solution_1(), solution_2(), solution_3()")
    print("Mini-project: mini_project_test_suite()")
    print("example_logging() - demonstrates logging module")
    print("=" * 70)
