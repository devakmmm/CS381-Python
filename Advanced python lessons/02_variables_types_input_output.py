"""
==============================================================================
CHAPTER 2: VARIABLES, DATA TYPES, INPUT AND OUTPUT
==============================================================================

LEARNING OBJECTIVES:
By the end of this chapter, you will be able to:
1. Understand what variables are and how they store data in memory
2. Identify and use Python's basic data types (int, float, str, bool)
3. Use input() effectively to get user data
4. Use print() with various formatting techniques
5. Convert between data types using type casting
6. Understand the difference between expressions and statements

==============================================================================
THEORY NOTES: WHAT ARE VARIABLES?
==============================================================================

A VARIABLE is a named container that stores a value in the computer's memory.

Mental Model - The Box Analogy:
┌─────────────────────────────────────────────────────────────────────┐
│ Think of memory as a wall of labeled boxes:                         │
│                                                                      │
│    ┌─────┐    ┌─────┐    ┌─────┐    ┌─────┐                        │
│    │ 25  │    │Alice│    │3.14 │    │True │                        │
│    └──┬──┘    └──┬──┘    └──┬──┘    └──┬──┘                        │
│       │          │          │          │                            │
│      age       name        pi       is_student                      │
│                                                                      │
│ - The box label is the variable NAME                                │
│ - The contents inside is the VALUE                                  │
│ - You can change what's inside (reassign)                           │
│ - You can look at what's inside (access)                            │
└─────────────────────────────────────────────────────────────────────┘

HOW ASSIGNMENT WORKS:
    variable_name = value
    
    The = sign means "assign" or "store", NOT "equals" in the math sense.
    
    age = 25
    ↑     ↑
    │     └── The value being stored
    └── The variable name (label for the box)

VARIABLE NAMING RULES:
1. Must start with a letter or underscore: age, _count, Name
2. Can contain letters, numbers, underscores: age1, my_var, count_2
3. Cannot start with a number: 1st_place ❌
4. Cannot use Python keywords: for, if, while, class, etc. ❌
5. Case sensitive: Age, age, AGE are THREE DIFFERENT variables

NAMING CONVENTIONS (PEP 8 Style):
- Use lowercase with underscores: user_name, total_count (snake_case)
- Be descriptive: temperature not t, user_age not ua
- Avoid single letters except for loops: i, j, k for loops are OK

==============================================================================
THEORY NOTES: DATA TYPES
==============================================================================

Every value in Python has a TYPE. The type determines what you can do with it.

FOUR FUNDAMENTAL TYPES:

┌─────────────────────────────────────────────────────────────────────────────┐
│ TYPE        │ DESCRIPTION              │ EXAMPLES                           │
├─────────────┼──────────────────────────┼────────────────────────────────────│
│ int         │ Whole numbers            │ 42, -17, 0, 1000000               │
│ float       │ Decimal numbers          │ 3.14, -0.5, 2.0, 1e10             │
│ str         │ Text (strings)           │ "Hello", 'Python', "123"          │
│ bool        │ True or False            │ True, False                        │
└─────────────────────────────────────────────────────────────────────────────┘

IMPORTANT DISTINCTIONS:

1. int vs float:
   - 5 is an int (integer, whole number)
   - 5.0 is a float (floating-point, decimal number)
   - Division (/) ALWAYS returns float: 10 / 2 = 5.0
   - Integer division (//) returns int: 10 // 2 = 5

2. str (strings):
   - Enclosed in quotes: "hello" or 'hello'
   - "123" is a STRING, not a number! You can't do math with it directly.
   - Strings can be added (concatenated): "Hello" + " " + "World" = "Hello World"
   - Strings can be multiplied: "Ha" * 3 = "HaHaHa"

3. bool (boolean):
   - Only two values: True and False (capitalized!)
   - Result of comparisons: 5 > 3 evaluates to True
   - Used in conditions (if statements, while loops)

CHECKING TYPES:
    type(value)  # Returns the type
    
    >>> type(42)
    <class 'int'>
    >>> type("Hello")
    <class 'str'>
    >>> type(3.14)
    <class 'float'>
    >>> type(True)
    <class 'bool'>

==============================================================================
THEORY NOTES: INPUT AND OUTPUT
==============================================================================

OUTPUT - print() function:

    print(value)                    # Basic output
    print(val1, val2, val3)        # Multiple values, space-separated
    print(value, end="")           # Don't add newline at end
    print(val1, val2, sep=", ")    # Custom separator

INPUT - input() function:

    variable = input(prompt)
    
    - Displays the prompt message
    - WAITS for user to type and press Enter
    - ALWAYS RETURNS A STRING (even if user types a number!)

CRITICAL CONCEPT - input() returns strings:
    
    age = input("Enter age: ")     # User types: 25
    print(type(age))               # <class 'str'> - it's "25", not 25!
    
    # This will FAIL:
    # next_year = age + 1          # Can't add string + int!
    
    # This works:
    age = int(input("Enter age: "))  # Convert to int
    next_year = age + 1              # Now math works!

==============================================================================
THEORY NOTES: TYPE CONVERSION (CASTING)
==============================================================================

Converting between types:

    int(x)      # Convert x to integer
    float(x)    # Convert x to float  
    str(x)      # Convert x to string
    bool(x)     # Convert x to boolean

Examples:
    int("42")       → 42        # String to int
    int(3.7)        → 3         # Float to int (truncates, no rounding!)
    float("3.14")   → 3.14      # String to float
    float(5)        → 5.0       # Int to float
    str(42)         → "42"      # Int to string
    str(3.14)       → "3.14"    # Float to string
    bool(1)         → True      # Non-zero numbers are True
    bool(0)         → False     # Zero is False
    bool("")        → False     # Empty string is False
    bool("hello")   → True      # Non-empty string is True

COMMON PATTERN for numeric input:
    number = int(input("Enter a whole number: "))
    decimal = float(input("Enter a decimal: "))

==============================================================================
WORKED EXAMPLES
==============================================================================
"""

# Example 1: Variable assignment and types
def example_variables_and_types():
    """Demonstrates variable creation and type checking."""
    print("=== Variable Assignment Demo ===")
    
    # Creating variables of different types
    age = 25              # int
    height = 5.9          # float
    name = "Alice"        # str
    is_student = True     # bool
    
    # Checking types
    print(f"age = {age}, type: {type(age)}")
    print(f"height = {height}, type: {type(height)}")
    print(f"name = {name}, type: {type(name)}")
    print(f"is_student = {is_student}, type: {type(is_student)}")
    
    # Reassigning variables (they can change!)
    print("\n--- Reassigning age ---")
    print(f"Before: age = {age}")
    age = 26  # Happy birthday!
    print(f"After: age = {age}")
    
    # Variables can even change type (dynamic typing)
    print("\n--- Dynamic typing demo ---")
    x = 10
    print(f"x = {x}, type: {type(x)}")
    x = "ten"  # Same variable, now holds a string!
    print(f"x = {x}, type: {type(x)}")

# Expected output:
# === Variable Assignment Demo ===
# age = 25, type: <class 'int'>
# height = 5.9, type: <class 'float'>
# name = Alice, type: <class 'str'>
# is_student = True, type: <class 'bool'>
#
# --- Reassigning age ---
# Before: age = 25
# After: age = 26
#
# --- Dynamic typing demo ---
# x = 10, type: <class 'int'>
# x = ten, type: <class 'str'>


# Example 2: Input and output patterns
def example_input_output():
    """Demonstrates various input/output techniques."""
    print("=== Input/Output Demo ===\n")
    
    # Basic input (returns string)
    name = input("What is your name? ")
    print(f"Hello, {name}!")
    
    # Numeric input (must convert)
    age_str = input("How old are you? ")
    print(f"You entered: '{age_str}' (this is a string)")
    
    age_int = int(age_str)  # Convert to integer
    print(f"Converted to int: {age_int}")
    print(f"Next year you'll be {age_int + 1}")
    
    # One-line pattern (convert immediately)
    favorite_number = int(input("What's your favorite number? "))
    print(f"Double your favorite number is {favorite_number * 2}")

# Sample run:
# === Input/Output Demo ===
#
# What is your name? Bob
# Hello, Bob!
# How old are you? 30
# You entered: '30' (this is a string)
# Converted to int: 30
# Next year you'll be 31
# What's your favorite number? 7
# Double your favorite number is 14


# Example 3: print() formatting options
def example_print_formatting():
    """Shows different ways to use print()."""
    print("=== Print Formatting Demo ===\n")
    
    name = "Alice"
    age = 25
    score = 95.5
    
    # Method 1: Comma-separated (adds spaces automatically)
    print("Method 1 - Comma separated:")
    print(name, age, score)
    print("Name:", name, "Age:", age)
    
    # Method 2: String concatenation (must convert to str)
    print("\nMethod 2 - Concatenation:")
    print("Name: " + name + ", Age: " + str(age))
    
    # Method 3: f-strings (RECOMMENDED - Python 3.6+)
    print("\nMethod 3 - f-strings (best!):")
    print(f"Name: {name}, Age: {age}, Score: {score}")
    print(f"In 5 years, {name} will be {age + 5}")  # Can do math inside!
    
    # Method 4: .format() method (older style)
    print("\nMethod 4 - .format() method:")
    print("Name: {}, Age: {}".format(name, age))
    
    # Special print parameters
    print("\nSpecial print parameters:")
    print("A", "B", "C", sep=" -> ")  # Custom separator
    print("No newline", end=" ")       # Don't add newline
    print("after this")                # Continues on same line

# Expected output:
# === Print Formatting Demo ===
#
# Method 1 - Comma separated:
# Alice 25 95.5
# Name: Alice Age: 25
#
# Method 2 - Concatenation:
# Name: Alice, Age: 25
#
# Method 3 - f-strings (best!):
# Name: Alice, Age: 25, Score: 95.5
# In 5 years, Alice will be 30
#
# Method 4 - .format() method:
# Name: Alice, Age: 25
#
# Special print parameters:
# A -> B -> C
# No newline after this


# Example 4: Type conversion demonstration
def example_type_conversion():
    """Shows how to convert between types."""
    print("=== Type Conversion Demo ===\n")
    
    # String to int
    str_number = "42"
    int_number = int(str_number)
    print(f"String '{str_number}' → int {int_number}")
    
    # String to float
    str_decimal = "3.14159"
    float_number = float(str_decimal)
    print(f"String '{str_decimal}' → float {float_number}")
    
    # Int to float
    whole = 5
    decimal = float(whole)
    print(f"Int {whole} → float {decimal}")
    
    # Float to int (TRUNCATES, doesn't round!)
    pi = 3.99999
    truncated = int(pi)
    print(f"Float {pi} → int {truncated} (truncated, not rounded!)")
    
    # Numbers to string
    x = 100
    x_str = str(x)
    print(f"Int {x} → String '{x_str}'")
    
    # Boolean conversions
    print("\nBoolean conversions:")
    print(f"bool(1) = {bool(1)}")       # True
    print(f"bool(0) = {bool(0)}")       # False
    print(f"bool(-5) = {bool(-5)}")     # True (any non-zero)
    print(f"bool('') = {bool('')}")     # False (empty string)
    print(f"bool('hi') = {bool('hi')}") # True (non-empty string)

# Expected output shown in function


# Example 5: Common input patterns
def example_input_patterns():
    """Shows common patterns for getting user input."""
    print("=== Common Input Patterns ===\n")
    
    # Pattern 1: Get string (direct)
    username = input("Username: ")
    
    # Pattern 2: Get integer
    age = int(input("Age: "))
    
    # Pattern 3: Get float
    weight = float(input("Weight (kg): "))
    
    # Pattern 4: Get multiple values on separate lines
    print("\nEnter three numbers:")
    num1 = float(input("First: "))
    num2 = float(input("Second: "))
    num3 = float(input("Third: "))
    average = (num1 + num2 + num3) / 3
    print(f"Average: {average}")
    
    # Summary
    print(f"\nSummary for {username}:")
    print(f"  Age: {age}")
    print(f"  Weight: {weight} kg")


"""
==============================================================================
PRACTICE PROBLEMS
==============================================================================

EASY (Problems 1-4):
"""

def practice_1_variable_swap():
    """
    EASY - Problem 1: Variable Swap
    Create two variables: a = 5 and b = 10
    Swap their values so that a = 10 and b = 5
    Print before and after to show the swap worked.
    
    Hint: You might need a third variable!
    
    Expected output:
    Before: a = 5, b = 10
    After: a = 10, b = 5
    """
    # YOUR CODE HERE
    pass


def practice_2_type_detective():
    """
    EASY - Problem 2: Type Detective
    Create variables with each type (int, float, str, bool).
    Print each variable's value AND its type.
    
    Expected output format:
    Value: 42, Type: <class 'int'>
    Value: 3.14, Type: <class 'float'>
    ... etc
    """
    # YOUR CODE HERE
    pass


def practice_3_user_bio():
    """
    EASY - Problem 3: User Bio
    Ask the user for their name and age.
    Calculate the year they were born (approximately).
    Print a short bio.
    
    Example:
    Enter your name: Alex
    Enter your age: 20
    
    Alex is 20 years old and was born around 2006.
    """
    # YOUR CODE HERE
    pass


def practice_4_string_repeat():
    """
    EASY - Problem 4: String Repeat
    Ask the user for a word and a number.
    Print the word repeated that many times.
    
    Example:
    Enter a word: Ha
    Enter a number: 5
    HaHaHaHaHa
    """
    # YOUR CODE HERE
    pass


"""
MEDIUM (Problems 5-7):
"""

def practice_5_seconds_converter():
    """
    MEDIUM - Problem 5: Seconds Converter
    Ask the user for a total number of seconds.
    Convert it to hours, minutes, and seconds.
    
    Example:
    Enter total seconds: 3661
    That is: 1 hour(s), 1 minute(s), and 1 second(s)
    
    Hint: Use integer division (//) and modulo (%)
    """
    # YOUR CODE HERE
    pass


def practice_6_tip_calculator():
    """
    MEDIUM - Problem 6: Tip Calculator
    Ask for: bill amount, tip percentage
    Calculate and display: tip amount, total bill
    
    Example:
    Enter bill amount: $50.00
    Enter tip percentage: 18
    
    Tip amount: $9.00
    Total: $59.00
    
    Note: Handle the $ sign in input OR just ask for numbers
    """
    # YOUR CODE HERE
    pass


def practice_7_grade_calculator():
    """
    MEDIUM - Problem 7: Grade Average
    Ask for 4 test scores.
    Calculate and display the average with 2 decimal places.
    
    Example:
    Enter score 1: 85
    Enter score 2: 90
    Enter score 3: 78
    Enter score 4: 92
    
    Average: 86.25
    """
    # YOUR CODE HERE
    pass


"""
HARD (Problems 8-10):
"""

def practice_8_bmi_calculator():
    """
    HARD - Problem 8: BMI Calculator
    Ask for weight (kg) and height (meters).
    Calculate BMI = weight / (height * height)
    Display BMI rounded to 1 decimal place.
    Display BMI category:
    - Below 18.5: Underweight
    - 18.5-24.9: Normal weight
    - 25-29.9: Overweight
    - 30+: Obese
    
    Example:
    Enter weight (kg): 70
    Enter height (m): 1.75
    
    Your BMI: 22.9
    Category: Normal weight
    
    Hint: For categories, you can use if/elif (from next chapter)
    OR just print the ranges for now
    """
    # YOUR CODE HERE
    pass


def practice_9_distance_converter():
    """
    HARD - Problem 9: Distance Unit Converter
    Ask for a distance in miles.
    Display the equivalent in:
    - Kilometers (1 mile = 1.60934 km)
    - Meters
    - Feet (1 mile = 5280 feet)
    - Yards (1 mile = 1760 yards)
    
    Format all outputs to 2 decimal places.
    
    Example:
    Enter distance in miles: 5
    
    5.00 miles is equal to:
      8.05 kilometers
      8046.70 meters
      26400.00 feet
      8800.00 yards
    """
    # YOUR CODE HERE
    pass


def practice_10_circle_calculator():
    """
    HARD - Problem 10: Circle Calculator
    Ask for the radius of a circle.
    Calculate and display (to 4 decimal places):
    - Diameter
    - Circumference (2 * pi * r)
    - Area (pi * r^2)
    
    Use pi = 3.14159265359 (or import math and use math.pi)
    
    Example:
    Enter radius: 5
    
    Circle with radius 5.0000:
      Diameter: 10.0000
      Circumference: 31.4159
      Area: 78.5398
    """
    # YOUR CODE HERE
    pass


"""
==============================================================================
SOLUTIONS
==============================================================================
"""

def solution_1_variable_swap():
    """Solution for Problem 1"""
    a = 5
    b = 10
    print(f"Before: a = {a}, b = {b}")
    
    # Method 1: Using a temporary variable
    temp = a
    a = b
    b = temp
    print(f"After: a = {a}, b = {b}")
    
    # Method 2: Python's elegant swap (shown as bonus)
    # a, b = b, a  # This does it in one line!


def solution_2_type_detective():
    """Solution for Problem 2"""
    my_int = 42
    my_float = 3.14
    my_str = "Hello"
    my_bool = True
    
    print(f"Value: {my_int}, Type: {type(my_int)}")
    print(f"Value: {my_float}, Type: {type(my_float)}")
    print(f"Value: {my_str}, Type: {type(my_str)}")
    print(f"Value: {my_bool}, Type: {type(my_bool)}")


def solution_3_user_bio():
    """Solution for Problem 3"""
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))
    
    current_year = 2026
    birth_year = current_year - age
    
    print(f"\n{name} is {age} years old and was born around {birth_year}.")


def solution_4_string_repeat():
    """Solution for Problem 4"""
    word = input("Enter a word: ")
    number = int(input("Enter a number: "))
    
    result = word * number
    print(result)


def solution_5_seconds_converter():
    """Solution for Problem 5"""
    total_seconds = int(input("Enter total seconds: "))
    
    hours = total_seconds // 3600        # 3600 seconds in an hour
    remaining = total_seconds % 3600     # What's left after hours
    minutes = remaining // 60            # 60 seconds in a minute
    seconds = remaining % 60             # What's left is seconds
    
    print(f"That is: {hours} hour(s), {minutes} minute(s), and {seconds} second(s)")


def solution_6_tip_calculator():
    """Solution for Problem 6"""
    bill = float(input("Enter bill amount: $"))
    tip_percent = float(input("Enter tip percentage: "))
    
    tip_amount = bill * (tip_percent / 100)
    total = bill + tip_amount
    
    print(f"\nTip amount: ${tip_amount:.2f}")
    print(f"Total: ${total:.2f}")


def solution_7_grade_calculator():
    """Solution for Problem 7"""
    score1 = float(input("Enter score 1: "))
    score2 = float(input("Enter score 2: "))
    score3 = float(input("Enter score 3: "))
    score4 = float(input("Enter score 4: "))
    
    average = (score1 + score2 + score3 + score4) / 4
    
    print(f"\nAverage: {average:.2f}")


def solution_8_bmi_calculator():
    """Solution for Problem 8"""
    weight = float(input("Enter weight (kg): "))
    height = float(input("Enter height (m): "))
    
    bmi = weight / (height * height)
    
    print(f"\nYour BMI: {bmi:.1f}")
    
    # Simple category display (full if/elif version in Chapter 4)
    print("\nBMI Categories:")
    print("  Below 18.5: Underweight")
    print("  18.5-24.9: Normal weight")
    print("  25-29.9: Overweight")
    print("  30+: Obese")


def solution_9_distance_converter():
    """Solution for Problem 9"""
    miles = float(input("Enter distance in miles: "))
    
    kilometers = miles * 1.60934
    meters = kilometers * 1000
    feet = miles * 5280
    yards = miles * 1760
    
    print(f"\n{miles:.2f} miles is equal to:")
    print(f"  {kilometers:.2f} kilometers")
    print(f"  {meters:.2f} meters")
    print(f"  {feet:.2f} feet")
    print(f"  {yards:.2f} yards")


def solution_10_circle_calculator():
    """Solution for Problem 10"""
    import math  # or use pi = 3.14159265359
    
    radius = float(input("Enter radius: "))
    
    diameter = 2 * radius
    circumference = 2 * math.pi * radius
    area = math.pi * radius ** 2
    
    print(f"\nCircle with radius {radius:.4f}:")
    print(f"  Diameter: {diameter:.4f}")
    print(f"  Circumference: {circumference:.4f}")
    print(f"  Area: {area:.4f}")


"""
==============================================================================
COMMON MISTAKES AND DEBUGGING TIPS
==============================================================================

MISTAKE 1: Forgetting input() returns a string
    age = input("Age: ")
    print(age + 1)  # TypeError! Can't add str + int
    
    FIX: age = int(input("Age: "))

MISTAKE 2: Using the wrong conversion function
    num = int("3.14")  # ValueError! Can't directly int a decimal string
    
    FIX: num = float("3.14") first, then int() if needed

MISTAKE 3: Confusing = and ==
    x = 5     # Assignment: put 5 in x
    x == 5    # Comparison: is x equal to 5? (returns True/False)

MISTAKE 4: Forgetting quotes on strings
    name = Alice  # NameError! Python thinks Alice is a variable
    
    FIX: name = "Alice"

MISTAKE 5: Case sensitivity
    Name = "Alice"
    print(name)  # NameError! 'name' is not defined (Name is)

MISTAKE 6: Integer division gotcha
    result = 7 / 2   # = 3.5 (float division)
    result = 7 // 2  # = 3 (integer division, truncates)

MISTAKE 7: Concatenating non-strings
    age = 25
    print("Age: " + age)  # TypeError!
    
    FIX: print("Age: " + str(age))
    BETTER: print(f"Age: {age}")

DEBUGGING TIP - Print your types!
    x = input("Number: ")
    print(f"Value: {x}, Type: {type(x)}")  # Helps find string/int issues

==============================================================================
END-OF-CHAPTER MINI-PROJECT: PERSONAL STATS CALCULATOR
==============================================================================

PROJECT SPECIFICATION:
Create a comprehensive personal statistics calculator.

Requirements:
1. Ask the user for:
   - Name
   - Age (years)
   - Height (in feet and inches, separately)
   - Weight (pounds)

2. Calculate and display:
   - Age in months, weeks, days (approximate)
   - Height in centimeters (1 inch = 2.54 cm)
   - Height in meters
   - Weight in kilograms (1 pound = 0.453592 kg)
   - BMI (kg/m^2)

3. Format all outputs nicely with appropriate decimal places.

4. Display everything in a formatted "report card" style output.
"""

def mini_project_personal_stats():
    """
    Mini-project solution: Personal Stats Calculator
    """
    print("=" * 50)
    print("       PERSONAL STATISTICS CALCULATOR")
    print("=" * 50)
    print()
    
    # Gather input
    name = input("Enter your name: ")
    age_years = int(input("Enter your age in years: "))
    height_feet = int(input("Enter your height (feet part): "))
    height_inches = int(input("Enter your height (inches part): "))
    weight_lbs = float(input("Enter your weight in pounds: "))
    
    # Calculations
    # Age conversions
    age_months = age_years * 12
    age_weeks = age_years * 52
    age_days = age_years * 365  # Ignoring leap years
    
    # Height conversions
    total_inches = (height_feet * 12) + height_inches
    height_cm = total_inches * 2.54
    height_m = height_cm / 100
    
    # Weight conversion
    weight_kg = weight_lbs * 0.453592
    
    # BMI calculation
    bmi = weight_kg / (height_m ** 2)
    
    # Display results
    print()
    print("=" * 50)
    print(f"       STATS REPORT FOR: {name.upper()}")
    print("=" * 50)
    print()
    print("AGE STATISTICS:")
    print(f"  Years:  {age_years}")
    print(f"  Months: {age_months}")
    print(f"  Weeks:  {age_weeks}")
    print(f"  Days:   {age_days} (approximately)")
    print()
    print("HEIGHT MEASUREMENTS:")
    print(f"  Imperial: {height_feet}' {height_inches}\"")
    print(f"  Metric:   {height_cm:.1f} cm ({height_m:.2f} m)")
    print()
    print("WEIGHT MEASUREMENTS:")
    print(f"  Imperial: {weight_lbs:.1f} lbs")
    print(f"  Metric:   {weight_kg:.1f} kg")
    print()
    print("BODY MASS INDEX (BMI):")
    print(f"  BMI: {bmi:.1f}")
    print()
    print("=" * 50)


"""
==============================================================================
CHAPTER SUMMARY
==============================================================================

Key Concepts Learned:
1. Variables store values in named "boxes" in memory
2. Python has four basic types: int, float, str, bool
3. input() ALWAYS returns a string - convert with int() or float()
4. print() can format output in many ways - f-strings are recommended
5. Type conversion (casting) changes values between types
6. Assignment (=) is different from comparison (==)

Next Chapter Preview:
We'll explore arithmetic operations in depth, including the age-to-minutes
and Fahrenheit-to-Celsius conversion programs from the handout.

==============================================================================
"""

if __name__ == "__main__":
    print("=" * 70)
    print("CHAPTER 2: VARIABLES, DATA TYPES, INPUT AND OUTPUT")
    print("=" * 70)
    print()
    
    print("--- Example 1: Variables and Types ---")
    example_variables_and_types()
    print()
    
    print("--- Example 3: Print Formatting ---")
    example_print_formatting()
    print()
    
    print("--- Example 4: Type Conversion ---")
    example_type_conversion()
    print()
    
    print("--- Solution Demos ---")
    print("\nSolution 1 (Variable Swap):")
    solution_1_variable_swap()
    
    print("\nSolution 2 (Type Detective):")
    solution_2_type_detective()
    
    print()
    print("=" * 70)
    print("Interactive examples available:")
    print("  example_input_output()")
    print("  example_input_patterns()")
    print("  mini_project_personal_stats()")
    print("=" * 70)
