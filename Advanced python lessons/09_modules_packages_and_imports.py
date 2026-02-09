"""
==============================================================================
CHAPTER 9: MODULES, PACKAGES, AND IMPORTS
==============================================================================

LEARNING OBJECTIVES:
By the end of this chapter, you will be able to:
1. Import and use modules
2. Create your own modules
3. Understand the Python import system
4. Work with packages (folders of modules)
5. Use common standard library modules
6. Understand if __name__ == "__main__"

==============================================================================
THEORY NOTES: MODULES
==============================================================================

A MODULE is a Python file (.py) containing code you can import and use.

IMPORT SYNTAX:
    import math                  # Import entire module
    import math as m             # Import with alias
    from math import sqrt        # Import specific item
    from math import sqrt, pi    # Import multiple items
    from math import *           # Import everything (avoid!)

USING IMPORTED ITEMS:
    import math
    print(math.sqrt(16))        # 4.0 (use module.function)
    
    from math import sqrt
    print(sqrt(16))             # 4.0 (use directly)
    
    import math as m
    print(m.sqrt(16))           # 4.0 (use alias)

WHY NOT 'from x import *'?
    - Unclear where names come from
    - May overwrite existing names
    - Hard to maintain
    
    # Bad: where does sqrt come from?
    from math import *
    from numpy import *
    sqrt(4)  # math.sqrt or numpy.sqrt?

==============================================================================
THEORY NOTES: THE STANDARD LIBRARY
==============================================================================

Python comes with "batteries included" - a rich standard library.

COMMONLY USED MODULES:

math       - Mathematical functions (sqrt, sin, cos, pi, e)
random     - Random numbers and choices
datetime   - Date and time handling
os         - Operating system interface
sys        - System-specific parameters
json       - JSON encoding/decoding
csv        - CSV file handling
collections - Specialized container types
itertools  - Iterator building blocks
functools  - Higher-order functions
re         - Regular expressions
pathlib    - Object-oriented paths

==============================================================================
THEORY NOTES: __name__ == "__main__"
==============================================================================

Every module has a __name__ attribute.

- When run directly: __name__ == "__main__"
- When imported: __name__ == module_name

This lets you write code that runs ONLY when executed directly:

    def useful_function():
        return "I can be imported"
    
    if __name__ == "__main__":
        # This only runs when file is executed directly
        # NOT when imported
        print("Running as main program")
        result = useful_function()
        print(result)

WHY USE THIS?
    - Put tests/demos in the if block
    - Module can be imported AND run directly
    - Prevents code from running on import

==============================================================================
WORKED EXAMPLES
==============================================================================
"""

import math
import random
import datetime
import os
import sys
from collections import Counter, defaultdict


def example_math_module():
    """Demonstrates the math module."""
    print("=== math Module ===\n")
    
    # Constants
    print(f"math.pi = {math.pi}")
    print(f"math.e = {math.e}")
    print(f"math.inf = {math.inf}")
    
    # Basic functions
    print(f"\nmath.sqrt(16) = {math.sqrt(16)}")
    print(f"math.pow(2, 10) = {math.pow(2, 10)}")
    print(f"math.log(100, 10) = {math.log(100, 10)}")
    
    # Trigonometry
    print(f"\nmath.sin(math.pi/2) = {math.sin(math.pi/2)}")
    print(f"math.cos(0) = {math.cos(0)}")
    print(f"math.degrees(math.pi) = {math.degrees(math.pi)}")
    
    # Rounding
    print(f"\nmath.floor(3.7) = {math.floor(3.7)}")
    print(f"math.ceil(3.2) = {math.ceil(3.2)}")
    print(f"math.trunc(-3.7) = {math.trunc(-3.7)}")
    
    # Other useful
    print(f"\nmath.factorial(5) = {math.factorial(5)}")
    print(f"math.gcd(48, 18) = {math.gcd(48, 18)}")


def example_random_module():
    """Demonstrates the random module."""
    print("=== random Module ===\n")
    
    # Basic random
    print(f"random.random() = {random.random()}")  # 0.0 to 1.0
    print(f"random.randint(1, 10) = {random.randint(1, 10)}")  # Inclusive
    print(f"random.randrange(1, 10) = {random.randrange(1, 10)}")  # Exclusive end
    
    # Random from sequence
    colors = ["red", "green", "blue", "yellow"]
    print(f"\nFrom {colors}:")
    print(f"  random.choice() = {random.choice(colors)}")
    print(f"  random.sample(2) = {random.sample(colors, 2)}")
    
    # Shuffle (modifies in place)
    nums = [1, 2, 3, 4, 5]
    random.shuffle(nums)
    print(f"\nShuffled [1,2,3,4,5] = {nums}")
    
    # Reproducible random (for testing)
    random.seed(42)
    print(f"\nWith seed(42): {random.random()}")
    random.seed(42)
    print(f"Same seed again: {random.random()}")


def example_datetime_module():
    """Demonstrates the datetime module."""
    print("=== datetime Module ===\n")
    
    # Current date/time
    now = datetime.datetime.now()
    today = datetime.date.today()
    
    print(f"datetime.now() = {now}")
    print(f"date.today() = {today}")
    
    # Components
    print(f"\nComponents of now:")
    print(f"  Year: {now.year}")
    print(f"  Month: {now.month}")
    print(f"  Day: {now.day}")
    print(f"  Hour: {now.hour}")
    print(f"  Minute: {now.minute}")
    
    # Formatting
    print(f"\nFormatting:")
    print(f"  strftime('%Y-%m-%d'): {now.strftime('%Y-%m-%d')}")
    print(f"  strftime('%B %d, %Y'): {now.strftime('%B %d, %Y')}")
    print(f"  strftime('%I:%M %p'): {now.strftime('%I:%M %p')}")
    
    # Date arithmetic
    delta = datetime.timedelta(days=7)
    next_week = today + delta
    print(f"\nDate arithmetic:")
    print(f"  Today + 7 days = {next_week}")


def example_os_sys_modules():
    """Demonstrates os and sys modules."""
    print("=== os and sys Modules ===\n")
    
    # os module
    print("os module:")
    print(f"  Current dir: {os.getcwd()}")
    print(f"  Platform: {sys.platform}")
    print(f"  Path sep: '{os.sep}'")
    
    # Environment variables
    print(f"\n  PATH exists: {'PATH' in os.environ}")
    print(f"  HOME: {os.environ.get('HOME', 'Not set')}")
    
    # sys module
    print("\nsys module:")
    print(f"  Python version: {sys.version_info.major}.{sys.version_info.minor}")
    print(f"  Executable: {sys.executable}")
    print(f"  sys.path length: {len(sys.path)} directories")


def example_collections_module():
    """Demonstrates collections module."""
    print("=== collections Module ===\n")
    
    # Counter
    print("Counter - count occurrences:")
    words = ['apple', 'banana', 'apple', 'cherry', 'banana', 'apple']
    counts = Counter(words)
    print(f"  Counter({words[:3]}...) = {counts}")
    print(f"  Most common 2: {counts.most_common(2)}")
    
    # defaultdict
    print("\ndefaultdict - auto-creates missing keys:")
    dd = defaultdict(list)
    dd['fruits'].append('apple')
    dd['fruits'].append('banana')
    dd['vegetables'].append('carrot')
    print(f"  After adding items: {dict(dd)}")
    print(f"  Accessing missing key: {dd['empty']}")  # Returns [], not KeyError


def example_creating_module():
    """Shows how to create and use your own module."""
    print("=== Creating Your Own Module ===\n")
    
    # In practice, you'd put this in a separate .py file
    module_code = '''
# mymodule.py
"""My custom utility module."""

PI = 3.14159

def greet(name):
    """Return a greeting."""
    return f"Hello, {name}!"

def square(x):
    """Return the square of x."""
    return x * x

class Calculator:
    """Simple calculator class."""
    def add(self, a, b):
        return a + b

if __name__ == "__main__":
    # This only runs when mymodule.py is executed directly
    print("Testing mymodule...")
    print(greet("World"))
    print(f"5 squared = {square(5)}")
'''
    
    print("Example module structure:")
    print("-" * 40)
    print(module_code)
    print("-" * 40)
    
    print("\nTo use this module:")
    print("  import mymodule")
    print("  print(mymodule.greet('Alice'))")
    print("  print(mymodule.square(5))")


"""
==============================================================================
PRACTICE PROBLEMS
==============================================================================
"""

def practice_1_random_password():
    """
    EASY - Problem 1: Random Password Generator
    Use random module to generate a password with:
    - Specified length
    - Mix of letters, digits, and symbols
    """
    pass


def practice_2_date_calculator():
    """
    MEDIUM - Problem 2: Date Calculator
    Calculate:
    - Days between two dates
    - What day of week a date falls on
    - Add/subtract days from a date
    """
    pass


def practice_3_word_analyzer():
    """
    HARD - Problem 3: Word Analyzer Module
    Create a mini module with functions:
    - word_frequency(text)
    - longest_words(text, n)
    - average_word_length(text)
    """
    pass


"""
==============================================================================
SOLUTIONS
==============================================================================
"""

def solution_1():
    import string
    
    def generate_password(length=12):
        chars = string.ascii_letters + string.digits + "!@#$%"
        return ''.join(random.choice(chars) for _ in range(length))
    
    print(f"Generated password: {generate_password(16)}")


def solution_2():
    def days_between(date1, date2):
        return abs((date2 - date1).days)
    
    def day_of_week(date):
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", 
                "Friday", "Saturday", "Sunday"]
        return days[date.weekday()]
    
    today = datetime.date.today()
    future = today + datetime.timedelta(days=100)
    
    print(f"Today: {today} ({day_of_week(today)})")
    print(f"In 100 days: {future} ({day_of_week(future)})")
    print(f"Days between: {days_between(today, future)}")


def solution_3():
    def word_frequency(text):
        words = text.lower().split()
        return dict(Counter(words))
    
    def longest_words(text, n=5):
        words = set(text.lower().split())
        return sorted(words, key=len, reverse=True)[:n]
    
    def average_word_length(text):
        words = text.split()
        if not words:
            return 0
        return sum(len(w) for w in words) / len(words)
    
    sample = "The quick brown fox jumps over the lazy dog"
    print(f"Frequency: {word_frequency(sample)}")
    print(f"Longest: {longest_words(sample, 3)}")
    print(f"Avg length: {average_word_length(sample):.2f}")


"""
==============================================================================
MINI-PROJECT: UTILITY TOOLKIT
==============================================================================
"""

def mini_project_toolkit():
    """
    A toolkit demonstrating multiple standard library modules.
    """
    print("=" * 50)
    print("     PYTHON UTILITY TOOLKIT")
    print("=" * 50)
    
    while True:
        print("\n1. Random number generator")
        print("2. Date calculator")
        print("3. Password generator")
        print("4. Math calculator")
        print("5. Exit")
        
        choice = input("\nChoice: ").strip()
        
        if choice == "1":
            low = int(input("Lower bound: "))
            high = int(input("Upper bound: "))
            print(f"Random number: {random.randint(low, high)}")
            
        elif choice == "2":
            print("Today:", datetime.date.today())
            days = int(input("Days to add/subtract: "))
            new_date = datetime.date.today() + datetime.timedelta(days=days)
            print(f"Result: {new_date}")
            
        elif choice == "3":
            import string
            length = int(input("Password length: "))
            chars = string.ascii_letters + string.digits + "!@#$%"
            password = ''.join(random.choice(chars) for _ in range(length))
            print(f"Password: {password}")
            
        elif choice == "4":
            print("Enter expression (e.g., sqrt(16), sin(pi/2)):")
            expr = input("> ")
            # Safe subset of math operations
            safe_dict = {k: getattr(math, k) for k in dir(math) if not k.startswith('_')}
            safe_dict['pi'] = math.pi
            safe_dict['e'] = math.e
            try:
                result = eval(expr, {"__builtins__": {}}, safe_dict)
                print(f"Result: {result}")
            except Exception as e:
                print(f"Error: {e}")
                
        elif choice == "5":
            print("Goodbye!")
            break


"""
==============================================================================
CHAPTER SUMMARY
==============================================================================

Importing:
- import module
- import module as alias
- from module import item
- Avoid: from module import *

Standard Library Highlights:
- math: Mathematical operations
- random: Random number generation
- datetime: Date/time handling
- os/sys: System operations
- collections: Specialized containers

if __name__ == "__main__":
- Code that runs only when file is executed directly
- Not when imported as module

Creating Modules:
- Any .py file is a module
- Use meaningful names
- Add docstrings
- Use the if __name__ guard

==============================================================================
"""

if __name__ == "__main__":
    print("=" * 70)
    print("CHAPTER 9: MODULES, PACKAGES, AND IMPORTS")
    print("=" * 70)
    print()
    
    example_math_module()
    print()
    
    example_random_module()
    print()
    
    example_datetime_module()
    print()
    
    example_os_sys_modules()
    print()
    
    example_collections_module()
    print()
    
    example_creating_module()
    print()
    
    print("=" * 70)
    print("Solutions: solution_1(), solution_2(), solution_3()")
    print("Mini-project: mini_project_toolkit()")
    print("=" * 70)
