"""
==============================================================================
CHAPTER 5: FUNCTIONS AND PROBLEM DECOMPOSITION
==============================================================================

LEARNING OBJECTIVES:
By the end of this chapter, you will be able to:
1. Define and call functions with parameters and return values
2. Understand the difference between parameters and arguments
3. Apply problem decomposition to break complex tasks into functions
4. Use default parameters and keyword arguments
5. Understand variable scope (local vs global)
6. Write and use docstrings for documentation
7. Apply the DRY principle (Don't Repeat Yourself)

==============================================================================
THEORY NOTES: WHAT ARE FUNCTIONS?
==============================================================================

A FUNCTION is a named, reusable block of code that performs a specific task.

WHY USE FUNCTIONS?
1. REUSABILITY: Write once, use many times
2. ORGANIZATION: Break complex problems into smaller pieces
3. READABILITY: Named functions make code self-documenting
4. TESTING: Easier to test small functions than large programs
5. MAINTENANCE: Fix a bug once, fixed everywhere

FUNCTION SYNTAX:
    
    def function_name(parameter1, parameter2):
        '''Docstring: describes what the function does'''
        # Function body (code)
        return result  # Optional: send value back

TERMINOLOGY:
    
    def greet(name):        # 'name' is a PARAMETER (variable in definition)
        return f"Hello, {name}!"
    
    message = greet("Alice")  # "Alice" is an ARGUMENT (value passed in)

MENTAL MODEL - Functions as Machines:

    ┌─────────────────────────────────────────────────────────────────┐
    │                         FUNCTION                                 │
    │                                                                  │
    │    INPUTS             PROCESS              OUTPUT                │
    │   (parameters)        (code)              (return)               │
    │                                                                  │
    │   ┌─────────┐     ┌───────────┐      ┌──────────┐              │
    │   │  name   │────▶│  Create   │─────▶│ "Hello,  │              │
    │   │("Alice")│     │  greeting │      │  Alice!" │              │
    │   └─────────┘     └───────────┘      └──────────┘              │
    │                                                                  │
    └─────────────────────────────────────────────────────────────────┘

==============================================================================
THEORY NOTES: RETURN VALUES
==============================================================================

RETURN sends a value back to where the function was called.

    def add(a, b):
        return a + b    # Returns the sum
    
    result = add(3, 5)  # result = 8

KEY CONCEPTS:
1. A function without return (or with bare return) returns None
2. return immediately exits the function
3. You can return any type: int, str, list, tuple, dict, etc.
4. You can return multiple values as a tuple

RETURNING MULTIPLE VALUES:
    
    def divide_with_remainder(a, b):
        quotient = a // b
        remainder = a % b
        return quotient, remainder  # Returns a tuple
    
    q, r = divide_with_remainder(17, 5)  # q=3, r=2

RETURN VS PRINT:
    - print() displays to screen (side effect, returns None)
    - return sends value back to caller (can be used in code)
    
    # BAD: Can't use the result
    def bad_add(a, b):
        print(a + b)  # Prints, but returns None
    
    x = bad_add(3, 5)  # x is None!
    
    # GOOD: Returns the result
    def good_add(a, b):
        return a + b  # Returns the value
    
    x = good_add(3, 5)  # x is 8

==============================================================================
THEORY NOTES: VARIABLE SCOPE
==============================================================================

SCOPE determines where a variable can be accessed.

LOCAL VARIABLES:
    - Created inside a function
    - Only accessible within that function
    - Destroyed when function ends

GLOBAL VARIABLES:
    - Created outside all functions
    - Accessible everywhere (but avoid modifying!)

    total = 0  # Global variable
    
    def add_to_total(x):
        local_var = 10  # Local variable
        print(total)    # Can READ global
        # total = total + x  # ERROR! Can't modify without 'global'
    
    add_to_total(5)
    # print(local_var)  # ERROR! local_var doesn't exist here

BEST PRACTICE: Avoid global variables! Pass values as parameters instead.

    # BAD: Using globals
    count = 0
    def increment():
        global count
        count += 1
    
    # GOOD: Using parameters and returns
    def increment(count):
        return count + 1
    
    my_count = increment(my_count)

==============================================================================
THEORY NOTES: PROBLEM DECOMPOSITION
==============================================================================

DECOMPOSITION: Breaking a complex problem into smaller, manageable functions.

THE DECOMPOSITION PROCESS:
1. Identify the main task
2. Break it into subtasks
3. Create a function for each subtask
4. Compose functions to solve the main task

Example: "Calculate and display a student's grade report"

    Main Task: Grade Report
        └── Subtask: Get student scores
        └── Subtask: Calculate average
        └── Subtask: Determine letter grade
        └── Subtask: Format and display report

    def get_scores():
        # Gets input from user
        
    def calculate_average(scores):
        # Returns average of scores
        
    def determine_grade(average):
        # Returns letter grade
        
    def display_report(name, scores, average, grade):
        # Prints formatted report
        
    def main():
        # Orchestrates all functions
        scores = get_scores()
        avg = calculate_average(scores)
        grade = determine_grade(avg)
        display_report("Student", scores, avg, grade)

==============================================================================
WORKED EXAMPLES
==============================================================================
"""

# ===========================================================================
# Example 1: Basic function definition and calling
# ===========================================================================

def example_basic_functions():
    """Demonstrates basic function concepts."""
    print("=== Basic Function Examples ===\n")
    
    # Function with no parameters, no return
    def say_hello():
        print("Hello, World!")
    
    print("Calling say_hello():")
    say_hello()
    
    # Function with parameter
    def greet(name):
        print(f"Hello, {name}!")
    
    print("\nCalling greet('Alice'):")
    greet("Alice")
    
    # Function with return value
    def add(a, b):
        return a + b
    
    print("\nCalling add(3, 5):")
    result = add(3, 5)
    print(f"Result: {result}")
    
    # Using return value in expression
    print(f"\nadd(10, 20) * 2 = {add(10, 20) * 2}")


# ===========================================================================
# Example 2: Parameters and arguments
# ===========================================================================

def example_parameters():
    """Demonstrates different parameter types."""
    print("=== Parameters and Arguments ===\n")
    
    # Required parameters
    def power(base, exponent):
        """Calculates base raised to exponent."""
        return base ** exponent
    
    print("Required parameters:")
    print(f"power(2, 3) = {power(2, 3)}")
    print(f"power(10, 2) = {power(10, 2)}")
    
    # Default parameters
    def greet(name, greeting="Hello"):
        """Greets a person with optional custom greeting."""
        return f"{greeting}, {name}!"
    
    print("\nDefault parameters:")
    print(greet("Alice"))              # Uses default
    print(greet("Bob", "Hi there"))    # Custom greeting
    
    # Keyword arguments
    def describe_person(name, age, city):
        """Describes a person."""
        return f"{name} is {age} years old and lives in {city}"
    
    print("\nKeyword arguments:")
    print(describe_person("Alice", 25, "Boston"))      # Positional
    print(describe_person(city="NYC", name="Bob", age=30))  # Keyword
    
    # Multiple return values
    def min_max(numbers):
        """Returns the min and max of a list."""
        return min(numbers), max(numbers)
    
    print("\nMultiple return values:")
    minimum, maximum = min_max([3, 1, 4, 1, 5, 9, 2, 6])
    print(f"Min: {minimum}, Max: {maximum}")


# ===========================================================================
# Example 3: Variable scope demonstration
# ===========================================================================

def example_scope():
    """Demonstrates local and global scope."""
    print("=== Variable Scope ===\n")
    
    # Global variable
    global_var = "I am global"
    
    def function_a():
        local_var = "I am local to function_a"
        print(f"Inside function_a:")
        print(f"  global_var: {global_var}")  # Can read global
        print(f"  local_var: {local_var}")
    
    def function_b():
        local_var = "I am local to function_b"  # Different local_var!
        print(f"\nInside function_b:")
        print(f"  global_var: {global_var}")
        print(f"  local_var: {local_var}")
    
    function_a()
    function_b()
    
    print(f"\nOutside functions:")
    print(f"  global_var: {global_var}")
    # print(local_var)  # Would cause error!
    
    print("\n--- Shadowing Example ---")
    
    x = 10  # Global x
    
    def shadow_demo():
        x = 20  # Local x (shadows global)
        print(f"Inside function: x = {x}")
    
    print(f"Before function: x = {x}")
    shadow_demo()
    print(f"After function: x = {x}")  # Global unchanged


# ===========================================================================
# Example 4: Function decomposition - Grade Report
# ===========================================================================

def example_decomposition():
    """
    Demonstrates problem decomposition with a grade report system.
    Shows how to break a complex problem into smaller functions.
    """
    print("=== Problem Decomposition: Grade Report ===\n")
    
    # Subtask 1: Get scores (simulated for demo)
    def get_scores():
        """Gets test scores. Returns a list of scores."""
        # In real use, this would use input()
        return [85, 92, 78, 95, 88]
    
    # Subtask 2: Calculate average
    def calculate_average(scores):
        """Calculates the average of a list of scores."""
        if len(scores) == 0:
            return 0
        return sum(scores) / len(scores)
    
    # Subtask 3: Determine letter grade
    def determine_grade(average):
        """Converts numeric average to letter grade."""
        if average >= 90:
            return 'A'
        elif average >= 80:
            return 'B'
        elif average >= 70:
            return 'C'
        elif average >= 60:
            return 'D'
        else:
            return 'F'
    
    # Subtask 4: Generate statistics
    def get_statistics(scores):
        """Returns min, max, and range of scores."""
        return min(scores), max(scores), max(scores) - min(scores)
    
    # Subtask 5: Format report
    def format_report(name, scores, average, grade, stats):
        """Creates a formatted grade report string."""
        minimum, maximum, score_range = stats
        lines = [
            "=" * 40,
            f"  GRADE REPORT FOR: {name.upper()}",
            "=" * 40,
            f"  Scores: {scores}",
            f"  Average: {average:.2f}",
            f"  Grade: {grade}",
            "-" * 40,
            f"  Highest: {maximum}",
            f"  Lowest: {minimum}",
            f"  Range: {score_range}",
            "=" * 40
        ]
        return "\n".join(lines)
    
    # Main orchestration function
    def generate_report(name):
        """Main function that orchestrates all subtasks."""
        scores = get_scores()
        average = calculate_average(scores)
        grade = determine_grade(average)
        stats = get_statistics(scores)
        report = format_report(name, scores, average, grade, stats)
        return report
    
    # Generate and print report
    report = generate_report("Alice Johnson")
    print(report)


# ===========================================================================
# Example 5: Docstrings and documentation
# ===========================================================================

def celsius_to_fahrenheit(celsius):
    """
    Convert temperature from Celsius to Fahrenheit.
    
    This function applies the standard conversion formula:
    F = C × 9/5 + 32
    
    Args:
        celsius (float): Temperature in Celsius
        
    Returns:
        float: Temperature in Fahrenheit
        
    Examples:
        >>> celsius_to_fahrenheit(0)
        32.0
        >>> celsius_to_fahrenheit(100)
        212.0
        >>> celsius_to_fahrenheit(-40)
        -40.0
    """
    return celsius * 9/5 + 32


def example_docstrings():
    """Demonstrates docstrings and documentation."""
    print("=== Docstrings ===\n")
    
    print("Accessing docstring with __doc__:")
    print(celsius_to_fahrenheit.__doc__)
    
    print("\nUsing help():")
    help(celsius_to_fahrenheit)


"""
==============================================================================
PRACTICE PROBLEMS
==============================================================================

EASY (Problems 1-4):
"""

def practice_1_square_function():
    """
    EASY - Problem 1: Square Function
    Write a function called 'square' that takes a number 
    and returns its square.
    
    Example:
    square(5) → 25
    square(-3) → 9
    """
    # YOUR CODE HERE
    # def square(n):
    #     ...
    pass


def practice_2_is_even():
    """
    EASY - Problem 2: Even Checker
    Write a function called 'is_even' that takes a number 
    and returns True if it's even, False otherwise.
    
    Example:
    is_even(4) → True
    is_even(7) → False
    """
    # YOUR CODE HERE
    pass


def practice_3_calculate_area():
    """
    EASY - Problem 3: Rectangle Area
    Write a function 'rectangle_area' that takes length and width
    and returns the area.
    
    Example:
    rectangle_area(5, 3) → 15
    """
    # YOUR CODE HERE
    pass


def practice_4_greeting_generator():
    """
    EASY - Problem 4: Custom Greeting
    Write a function 'make_greeting' with parameters:
    - name (required)
    - greeting (default: "Hello")
    - punctuation (default: "!")
    
    Return the complete greeting string.
    
    Example:
    make_greeting("Alice") → "Hello, Alice!"
    make_greeting("Bob", "Hi") → "Hi, Bob!"
    make_greeting("Eve", "Hey", "?") → "Hey, Eve?"
    """
    # YOUR CODE HERE
    pass


"""
MEDIUM (Problems 5-7):
"""

def practice_5_temperature_converter():
    """
    MEDIUM - Problem 5: Temperature Converter Suite
    Create THREE functions:
    1. celsius_to_fahrenheit(c) - returns F
    2. fahrenheit_to_celsius(f) - returns C
    3. celsius_to_kelvin(c) - returns K
    
    Then create a main function 'convert_temperature' that:
    - Takes a value and a 'from_unit' ('C', 'F', or 'K')
    - Returns a dictionary with conversions to all other units
    
    Example:
    convert_temperature(100, 'C') → {'F': 212.0, 'K': 373.15}
    """
    # YOUR CODE HERE
    pass


def practice_6_password_generator():
    """
    MEDIUM - Problem 6: Password Generator
    Write a function 'generate_password' that takes:
    - length (int): desired password length
    - include_upper (bool, default True)
    - include_digits (bool, default True)
    - include_special (bool, default False)
    
    Returns a random password meeting the criteria.
    
    Hint: import random; random.choice(string)
    """
    # YOUR CODE HERE
    pass


def practice_7_statistics_calculator():
    """
    MEDIUM - Problem 7: Statistics Calculator
    Create functions for:
    1. mean(numbers) - returns average
    2. median(numbers) - returns middle value
    3. mode(numbers) - returns most frequent value
    4. calculate_all_stats(numbers) - returns dict with all three
    
    Example:
    numbers = [1, 2, 2, 3, 4]
    mean(numbers) → 2.4
    median(numbers) → 2
    mode(numbers) → 2
    calculate_all_stats(numbers) → {'mean': 2.4, 'median': 2, 'mode': 2}
    """
    # YOUR CODE HERE
    pass


"""
HARD (Problems 8-10):
"""

def practice_8_recursive_factorial():
    """
    HARD - Problem 8: Recursive Factorial
    Write a RECURSIVE function 'factorial' that calculates n!
    
    Base case: factorial(0) = 1
    Recursive case: factorial(n) = n * factorial(n-1)
    
    Example:
    factorial(5) → 120 (5 * 4 * 3 * 2 * 1)
    
    Also write an iterative version 'factorial_iterative' for comparison.
    """
    # YOUR CODE HERE
    pass


def practice_9_prime_functions():
    """
    HARD - Problem 9: Prime Number Functions
    Create these functions:
    1. is_prime(n) - returns True if n is prime
    2. get_prime_factors(n) - returns list of prime factors
    3. primes_up_to(n) - returns list of all primes up to n
    
    Example:
    is_prime(17) → True
    get_prime_factors(60) → [2, 2, 3, 5]
    primes_up_to(20) → [2, 3, 5, 7, 11, 13, 17, 19]
    """
    # YOUR CODE HERE
    pass


def practice_10_calculator_with_functions():
    """
    HARD - Problem 10: Function-Based Calculator
    Create a calculator system with these functions:
    - add(a, b), subtract(a, b), multiply(a, b), divide(a, b)
    - get_operation(op_string) - returns the appropriate function
    - calculate(a, op, b) - uses get_operation to perform calculation
    - interactive_calculator() - runs a loop taking user input
    
    Example:
    calculate(10, '+', 5) → 15
    calculate(10, '/', 3) → 3.333...
    
    The interactive version should handle errors gracefully.
    """
    # YOUR CODE HERE
    pass


"""
==============================================================================
SOLUTIONS
==============================================================================
"""

def solution_1_square():
    """Solution for Problem 1"""
    def square(n):
        return n * n
    
    # Test
    print(f"square(5) = {square(5)}")
    print(f"square(-3) = {square(-3)}")
    print(f"square(0) = {square(0)}")


def solution_2_is_even():
    """Solution for Problem 2"""
    def is_even(n):
        return n % 2 == 0
    
    # Test
    print(f"is_even(4) = {is_even(4)}")
    print(f"is_even(7) = {is_even(7)}")
    print(f"is_even(0) = {is_even(0)}")


def solution_3_rectangle_area():
    """Solution for Problem 3"""
    def rectangle_area(length, width):
        return length * width
    
    # Test
    print(f"rectangle_area(5, 3) = {rectangle_area(5, 3)}")
    print(f"rectangle_area(10, 10) = {rectangle_area(10, 10)}")


def solution_4_greeting():
    """Solution for Problem 4"""
    def make_greeting(name, greeting="Hello", punctuation="!"):
        return f"{greeting}, {name}{punctuation}"
    
    # Test
    print(make_greeting("Alice"))
    print(make_greeting("Bob", "Hi"))
    print(make_greeting("Eve", "Hey", "?"))


def solution_5_temperature():
    """Solution for Problem 5"""
    def celsius_to_fahrenheit(c):
        return c * 9/5 + 32
    
    def fahrenheit_to_celsius(f):
        return (f - 32) * 5/9
    
    def celsius_to_kelvin(c):
        return c + 273.15
    
    def kelvin_to_celsius(k):
        return k - 273.15
    
    def convert_temperature(value, from_unit):
        """Convert temperature to all other units."""
        # First convert to Celsius as intermediate
        if from_unit == 'C':
            celsius = value
        elif from_unit == 'F':
            celsius = fahrenheit_to_celsius(value)
        elif from_unit == 'K':
            celsius = kelvin_to_celsius(value)
        else:
            raise ValueError(f"Unknown unit: {from_unit}")
        
        result = {
            'C': celsius,
            'F': celsius_to_fahrenheit(celsius),
            'K': celsius_to_kelvin(celsius)
        }
        # Remove the 'from' unit
        del result[from_unit]
        return result
    
    # Test
    print(f"convert_temperature(100, 'C') = {convert_temperature(100, 'C')}")
    print(f"convert_temperature(32, 'F') = {convert_temperature(32, 'F')}")


def solution_6_password_generator():
    """Solution for Problem 6"""
    import random
    import string
    
    def generate_password(length, include_upper=True, include_digits=True, include_special=False):
        # Build character pool
        chars = string.ascii_lowercase
        if include_upper:
            chars += string.ascii_uppercase
        if include_digits:
            chars += string.digits
        if include_special:
            chars += "!@#$%^&*"
        
        # Generate password
        password = ''.join(random.choice(chars) for _ in range(length))
        return password
    
    # Test
    print("Generated passwords:")
    print(f"  Basic (8 chars): {generate_password(8)}")
    print(f"  No upper (10): {generate_password(10, include_upper=False)}")
    print(f"  With special (12): {generate_password(12, include_special=True)}")


def solution_7_statistics():
    """Solution for Problem 7"""
    def mean(numbers):
        if len(numbers) == 0:
            return 0
        return sum(numbers) / len(numbers)
    
    def median(numbers):
        sorted_nums = sorted(numbers)
        n = len(sorted_nums)
        if n == 0:
            return 0
        mid = n // 2
        if n % 2 == 0:  # Even count
            return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2
        else:  # Odd count
            return sorted_nums[mid]
    
    def mode(numbers):
        if len(numbers) == 0:
            return None
        counts = {}
        for num in numbers:
            counts[num] = counts.get(num, 0) + 1
        return max(counts, key=counts.get)
    
    def calculate_all_stats(numbers):
        return {
            'mean': mean(numbers),
            'median': median(numbers),
            'mode': mode(numbers)
        }
    
    # Test
    numbers = [1, 2, 2, 3, 4]
    print(f"Numbers: {numbers}")
    print(f"Mean: {mean(numbers)}")
    print(f"Median: {median(numbers)}")
    print(f"Mode: {mode(numbers)}")
    print(f"All stats: {calculate_all_stats(numbers)}")


def solution_8_factorial():
    """Solution for Problem 8"""
    # Recursive version
    def factorial_recursive(n):
        """Calculate factorial recursively."""
        if n == 0 or n == 1:
            return 1
        return n * factorial_recursive(n - 1)
    
    # Iterative version
    def factorial_iterative(n):
        """Calculate factorial iteratively."""
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result
    
    # Test both
    for n in [0, 1, 5, 10]:
        r = factorial_recursive(n)
        i = factorial_iterative(n)
        print(f"factorial({n}) = {r} (recursive), {i} (iterative)")


def solution_9_primes():
    """Solution for Problem 9"""
    def is_prime(n):
        """Check if n is prime."""
        if n < 2:
            return False
        if n == 2:
            return True
        if n % 2 == 0:
            return False
        for i in range(3, int(n ** 0.5) + 1, 2):
            if n % i == 0:
                return False
        return True
    
    def get_prime_factors(n):
        """Get list of prime factors (with repetition)."""
        factors = []
        d = 2
        while d * d <= n:
            while n % d == 0:
                factors.append(d)
                n //= d
            d += 1
        if n > 1:
            factors.append(n)
        return factors
    
    def primes_up_to(n):
        """Get all primes up to n."""
        return [x for x in range(2, n + 1) if is_prime(x)]
    
    # Test
    print(f"is_prime(17) = {is_prime(17)}")
    print(f"is_prime(18) = {is_prime(18)}")
    print(f"get_prime_factors(60) = {get_prime_factors(60)}")
    print(f"primes_up_to(20) = {primes_up_to(20)}")


def solution_10_calculator():
    """Solution for Problem 10"""
    # Basic operations
    def add(a, b):
        return a + b
    
    def subtract(a, b):
        return a - b
    
    def multiply(a, b):
        return a * b
    
    def divide(a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    
    # Operation lookup
    def get_operation(op_string):
        """Returns function based on operator string."""
        operations = {
            '+': add,
            '-': subtract,
            '*': multiply,
            '/': divide
        }
        if op_string not in operations:
            raise ValueError(f"Unknown operator: {op_string}")
        return operations[op_string]
    
    # Calculate using operation lookup
    def calculate(a, op, b):
        """Perform calculation using operator string."""
        operation = get_operation(op)
        return operation(a, b)
    
    # Interactive calculator
    def interactive_calculator():
        """Run interactive calculator loop."""
        print("=== Interactive Calculator ===")
        print("Format: number operator number (e.g., 10 + 5)")
        print("Type 'quit' to exit")
        
        while True:
            user_input = input("\nEnter calculation: ").strip()
            
            if user_input.lower() == 'quit':
                print("Goodbye!")
                break
            
            try:
                parts = user_input.split()
                if len(parts) != 3:
                    print("Error: Use format 'number operator number'")
                    continue
                
                a = float(parts[0])
                op = parts[1]
                b = float(parts[2])
                
                result = calculate(a, op, b)
                print(f"Result: {a} {op} {b} = {result}")
                
            except ValueError as e:
                print(f"Error: {e}")
            except Exception as e:
                print(f"Unexpected error: {e}")
    
    # Demo (non-interactive)
    print("Demo:")
    print(f"calculate(10, '+', 5) = {calculate(10, '+', 5)}")
    print(f"calculate(10, '/', 3) = {calculate(10, '/', 3):.4f}")


"""
==============================================================================
COMMON MISTAKES AND DEBUGGING TIPS
==============================================================================

MISTAKE 1: Forgetting to return
    def add(a, b):
        result = a + b  # Forgot return!
    
    x = add(3, 5)  # x is None!

MISTAKE 2: Modifying mutable default arguments
    def append_to(element, my_list=[]):  # DON'T DO THIS!
        my_list.append(element)
        return my_list
    
    append_to(1)  # [1]
    append_to(2)  # [1, 2] - same list!
    
    # FIX:
    def append_to(element, my_list=None):
        if my_list is None:
            my_list = []
        my_list.append(element)
        return my_list

MISTAKE 3: Confusing print and return
    def double(x):
        print(x * 2)  # This prints, doesn't return
    
    result = double(5)  # result is None!

MISTAKE 4: Using global variables unnecessarily
    # BAD:
    total = 0
    def add_to_total(x):
        global total
        total += x
    
    # GOOD:
    def add(total, x):
        return total + x

MISTAKE 5: Calling a function without parentheses
    def greet():
        print("Hello")
    
    greet   # This is just the function object!
    greet() # This CALLS the function

DEBUGGING TIP: Print function inputs and outputs
    def mystery_function(x, y):
        print(f"DEBUG: Input x={x}, y={y}")
        result = some_complex_calculation(x, y)
        print(f"DEBUG: Output = {result}")
        return result

==============================================================================
END-OF-CHAPTER MINI-PROJECT: GRADE BOOK SYSTEM
==============================================================================

PROJECT SPECIFICATION:
Create a complete grade book system using proper function decomposition.

Requirements:
1. Functions to create:
   - add_student(gradebook, name) - adds student with empty grades
   - add_grade(gradebook, name, grade) - adds grade to student
   - get_student_average(gradebook, name) - returns student's average
   - get_class_average(gradebook) - returns overall class average
   - get_top_student(gradebook) - returns name of highest average
   - print_report(gradebook) - prints formatted class report

2. The gradebook should be a dictionary: {name: [list of grades]}

3. Handle edge cases (no students, no grades, student not found)

4. Create a main menu for interaction
"""

def mini_project_gradebook():
    """
    Mini-project solution: Grade Book System
    """
    
    # Core functions
    def add_student(gradebook, name):
        """Add a new student to the gradebook."""
        if name in gradebook:
            return False, f"Student '{name}' already exists"
        gradebook[name] = []
        return True, f"Student '{name}' added successfully"
    
    def add_grade(gradebook, name, grade):
        """Add a grade to a student."""
        if name not in gradebook:
            return False, f"Student '{name}' not found"
        if not 0 <= grade <= 100:
            return False, "Grade must be between 0 and 100"
        gradebook[name].append(grade)
        return True, f"Grade {grade} added for {name}"
    
    def get_student_average(gradebook, name):
        """Calculate a student's average grade."""
        if name not in gradebook:
            return None
        grades = gradebook[name]
        if len(grades) == 0:
            return 0.0
        return sum(grades) / len(grades)
    
    def get_class_average(gradebook):
        """Calculate the class average."""
        all_grades = []
        for grades in gradebook.values():
            all_grades.extend(grades)
        if len(all_grades) == 0:
            return 0.0
        return sum(all_grades) / len(all_grades)
    
    def get_top_student(gradebook):
        """Find the student with the highest average."""
        if not gradebook:
            return None
        
        top_name = None
        top_avg = -1
        
        for name in gradebook:
            avg = get_student_average(gradebook, name)
            if avg is not None and avg > top_avg:
                top_avg = avg
                top_name = name
        
        return top_name, top_avg
    
    def get_letter_grade(average):
        """Convert numeric average to letter grade."""
        if average >= 90:
            return 'A'
        elif average >= 80:
            return 'B'
        elif average >= 70:
            return 'C'
        elif average >= 60:
            return 'D'
        else:
            return 'F'
    
    def print_report(gradebook):
        """Print a formatted class report."""
        print("\n" + "=" * 50)
        print("          CLASS GRADE REPORT")
        print("=" * 50)
        
        if not gradebook:
            print("No students in gradebook.")
            return
        
        for name in sorted(gradebook.keys()):
            avg = get_student_average(gradebook, name)
            letter = get_letter_grade(avg)
            grades = gradebook[name]
            print(f"\n{name}:")
            print(f"  Grades: {grades if grades else 'No grades yet'}")
            print(f"  Average: {avg:.2f} ({letter})")
        
        print("\n" + "-" * 50)
        print(f"Class Average: {get_class_average(gradebook):.2f}")
        
        top = get_top_student(gradebook)
        if top[0]:
            print(f"Top Student: {top[0]} ({top[1]:.2f})")
        print("=" * 50)
    
    # Interactive menu
    def main_menu():
        """Run the interactive gradebook system."""
        gradebook = {}
        
        print("\n" + "=" * 50)
        print("       GRADE BOOK MANAGEMENT SYSTEM")
        print("=" * 50)
        
        while True:
            print("\n--- Menu ---")
            print("1. Add student")
            print("2. Add grade")
            print("3. View student average")
            print("4. View class report")
            print("5. Exit")
            
            choice = input("\nChoice: ").strip()
            
            if choice == '1':
                name = input("Student name: ").strip()
                success, msg = add_student(gradebook, name)
                print(msg)
            
            elif choice == '2':
                name = input("Student name: ").strip()
                try:
                    grade = float(input("Grade (0-100): "))
                    success, msg = add_grade(gradebook, name, grade)
                    print(msg)
                except ValueError:
                    print("Invalid grade!")
            
            elif choice == '3':
                name = input("Student name: ").strip()
                avg = get_student_average(gradebook, name)
                if avg is None:
                    print(f"Student '{name}' not found")
                else:
                    letter = get_letter_grade(avg)
                    print(f"{name}'s average: {avg:.2f} ({letter})")
            
            elif choice == '4':
                print_report(gradebook)
            
            elif choice == '5':
                print("Goodbye!")
                break
            
            else:
                print("Invalid choice")
    
    # Run demo with sample data
    print("=== Gradebook System Demo ===")
    
    gradebook = {}
    
    # Add sample students and grades
    add_student(gradebook, "Alice")
    add_student(gradebook, "Bob")
    add_student(gradebook, "Charlie")
    
    add_grade(gradebook, "Alice", 95)
    add_grade(gradebook, "Alice", 88)
    add_grade(gradebook, "Alice", 92)
    
    add_grade(gradebook, "Bob", 78)
    add_grade(gradebook, "Bob", 82)
    add_grade(gradebook, "Bob", 85)
    
    add_grade(gradebook, "Charlie", 90)
    add_grade(gradebook, "Charlie", 93)
    add_grade(gradebook, "Charlie", 87)
    
    print_report(gradebook)
    
    # Uncomment to run interactive mode:
    # main_menu()


"""
==============================================================================
CHAPTER SUMMARY
==============================================================================

Key Concepts Learned:
1. Functions encapsulate reusable code with def, parameters, and return
2. Parameters are in definitions; arguments are passed when calling
3. Default parameters make arguments optional
4. Return sends values back; None is returned if no return statement
5. Variable scope: local variables are inside functions, global outside
6. Problem decomposition breaks complex problems into smaller functions
7. Docstrings document what functions do

Next Chapter Preview:
We'll explore strings in depth - methods, formatting, slicing, and
how to manipulate text effectively in Python.

==============================================================================
"""

if __name__ == "__main__":
    print("=" * 70)
    print("CHAPTER 5: FUNCTIONS AND PROBLEM DECOMPOSITION")
    print("=" * 70)
    print()
    
    example_basic_functions()
    print()
    
    example_parameters()
    print()
    
    example_scope()
    print()
    
    example_decomposition()
    print()
    
    print("=" * 70)
    print("Run these for more demos:")
    print("  solution_8_factorial()")
    print("  solution_9_primes()")
    print("  solution_10_calculator()")
    print("  mini_project_gradebook()")
    print("=" * 70)
