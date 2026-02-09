"""
==============================================================================
CHAPTER 3: ARITHMETIC OPERATIONS AND UNIT CONVERSIONS
==============================================================================

LEARNING OBJECTIVES:
By the end of this chapter, you will be able to:
1. Use all Python arithmetic operators correctly
2. Understand operator precedence (order of operations)
3. Apply the modulo operator for real-world problems
4. Write unit conversion programs
5. Handle integer vs. float division appropriately
6. Format numeric output professionally

==============================================================================
HANDOUT ANSWERS: AGE CONVERSIONS & TEMPERATURE CONVERSION
==============================================================================

This chapter directly answers these handout questions:
- B) Age in years → age in minutes (ignore leap years)
- J) Age in years → days lived (no leap years)
- C) Fahrenheit → Celsius conversion using (F - 32) * 5/9

==============================================================================
THEORY NOTES: ARITHMETIC OPERATORS
==============================================================================

Python's arithmetic operators:

┌─────────┬─────────────────────┬───────────────────────────────────────────┐
│ OPERATOR │ NAME                │ EXAMPLE                                   │
├─────────┼─────────────────────┼───────────────────────────────────────────│
│    +    │ Addition            │ 5 + 3 = 8                                 │
│    -    │ Subtraction         │ 5 - 3 = 2                                 │
│    *    │ Multiplication      │ 5 * 3 = 15                                │
│    /    │ Division (float)    │ 5 / 3 = 1.6666...                         │
│    //   │ Integer Division    │ 5 // 3 = 1 (floor division)               │
│    %    │ Modulo (remainder)  │ 5 % 3 = 2                                 │
│    **   │ Exponentiation      │ 5 ** 3 = 125 (5 cubed)                    │
└─────────┴─────────────────────┴───────────────────────────────────────────┘

KEY DISTINCTION: / vs //

    / (Division) - ALWAYS returns a float:
        10 / 2 = 5.0     (not 5!)
        10 / 3 = 3.3333...
    
    // (Integer Division) - Returns floor of division (truncates toward negative infinity):
        10 // 3 = 3      (not 3.33)
        10 // 2 = 5      (integer)
        -10 // 3 = -4    (floor, not -3!)

THE MODULO OPERATOR (%) - Extremely Useful!

    The modulo gives you the REMAINDER after division.
    
    17 % 5 = 2    because 17 = 5 * 3 + 2
    20 % 4 = 0    because 20 = 4 * 5 + 0 (divides evenly)
    7 % 2 = 1     odd number (remainder when divided by 2)
    8 % 2 = 0     even number (divides evenly by 2)
    
    Common uses:
    - Check if even/odd: n % 2 == 0 means even
    - Wrap around (clock math): hour % 12
    - Extract digits: 1234 % 10 = 4 (last digit)
    - Check divisibility: n % d == 0 means n divisible by d

==============================================================================
THEORY NOTES: OPERATOR PRECEDENCE (ORDER OF OPERATIONS)
==============================================================================

Python follows standard mathematical order of operations (PEMDAS):

1. Parentheses ()           - Highest priority
2. Exponentiation **
3. Unary +, - (positive/negative signs)
4. Multiplication, Division, Floor Division, Modulo: *, /, //, %
5. Addition, Subtraction: +, -

Examples:
    2 + 3 * 4 = 2 + 12 = 14     (multiplication first)
    (2 + 3) * 4 = 5 * 4 = 20    (parentheses change order)
    2 ** 3 ** 2 = 2 ** 9 = 512  (exponentiation is right-associative!)
    10 - 3 - 2 = 7 - 2 = 5      (left to right for same precedence)

BEST PRACTICE: When in doubt, use parentheses! They make code clearer.
    
    # Confusing:
    result = a + b * c / d - e ** f
    
    # Clear:
    result = a + ((b * c) / d) - (e ** f)

==============================================================================
THEORY NOTES: NUMERIC FORMATTING
==============================================================================

f-strings allow precise numeric formatting:

    value = 3.14159265359
    
    # Basic decimal places
    print(f"{value:.2f}")    # 3.14 (2 decimal places)
    print(f"{value:.4f}")    # 3.1416 (4 decimal places, rounds)
    
    # Width and alignment
    print(f"{value:10.2f}")  #       3.14 (10 chars wide, right-aligned)
    print(f"{value:<10.2f}") # 3.14       (10 chars wide, left-aligned)
    
    # Thousands separator
    big = 1234567890
    print(f"{big:,}")        # 1,234,567,890
    
    # Percentage
    ratio = 0.856
    print(f"{ratio:.1%}")    # 85.6%
    
    # Scientific notation
    print(f"{value:e}")      # 3.141593e+00

==============================================================================
WORKED EXAMPLES
==============================================================================
"""

# ===========================================================================
# HANDOUT ANSWER B: Age in years → Age in minutes
# ===========================================================================

def age_to_minutes():
    """
    HANDOUT ANSWER B:
    Convert age in years to age in minutes (ignoring leap years).
    
    Calculation:
    - 1 year = 365 days (ignoring leap years)
    - 1 day = 24 hours
    - 1 hour = 60 minutes
    
    So: minutes = years * 365 * 24 * 60
    """
    print("=== Age to Minutes Converter ===\n")
    
    # Get input
    age_years = int(input("Enter your age in years: "))
    
    # Calculate
    # Breaking down the math step by step:
    days_per_year = 365
    hours_per_day = 24
    minutes_per_hour = 60
    
    # Total minutes lived
    total_minutes = age_years * days_per_year * hours_per_day * minutes_per_hour
    
    # Alternative one-liner:
    # total_minutes = age_years * 365 * 24 * 60
    
    # Display result
    print(f"\nYou have lived approximately {total_minutes:,} minutes!")
    
    # Breakdown for educational purposes
    print("\n--- Calculation Breakdown ---")
    total_days = age_years * days_per_year
    total_hours = total_days * hours_per_day
    print(f"  Years:   {age_years}")
    print(f"  Days:    {total_days:,}")
    print(f"  Hours:   {total_hours:,}")
    print(f"  Minutes: {total_minutes:,}")

# Sample run:
# === Age to Minutes Converter ===
#
# Enter your age in years: 25
#
# You have lived approximately 13,140,000 minutes!
#
# --- Calculation Breakdown ---
#   Years:   25
#   Days:    9,125
#   Hours:   219,000
#   Minutes: 13,140,000


# ===========================================================================
# HANDOUT ANSWER J: Age in years → Days lived
# ===========================================================================

def age_to_days():
    """
    HANDOUT ANSWER J:
    Program to convert age in years to days lived (no leap years).
    
    Simple calculation: days = years * 365
    """
    print("=== Age to Days Converter ===\n")
    
    age_years = int(input("Enter your age in years: "))
    
    days_lived = age_years * 365
    
    print(f"\nYou have lived approximately {days_lived:,} days!")
    print(f"\nThat's {days_lived * 24:,} hours of life!")

# Sample run:
# === Age to Days Converter ===
#
# Enter your age in years: 20
#
# You have lived approximately 7,300 days!
#
# That's 175,200 hours of life!


# ===========================================================================
# HANDOUT ANSWER C: Fahrenheit to Celsius Conversion
# ===========================================================================

def fahrenheit_to_celsius():
    """
    HANDOUT ANSWER C:
    Convert Fahrenheit to Celsius using the formula:
    C = (F - 32) * 5/9
    
    This formula works because:
    - Water freezes at 32°F = 0°C
    - Water boils at 212°F = 100°C
    - The ratio between the scales is 5/9 (or 100/180)
    """
    print("=== Fahrenheit to Celsius Converter ===\n")
    
    # Get input
    fahrenheit = float(input("Enter temperature in Fahrenheit: "))
    
    # Apply the formula: C = (F - 32) * 5/9
    celsius = (fahrenheit - 32) * 5 / 9
    
    # Display result
    print(f"\n{fahrenheit}°F = {celsius:.2f}°C")
    
    # Show some reference points
    print("\n--- Reference Temperatures ---")
    print("  Water freezes: 32°F = 0°C")
    print("  Room temp:     68°F ≈ 20°C")
    print("  Body temp:     98.6°F ≈ 37°C")
    print("  Water boils:   212°F = 100°C")

# Sample run:
# === Fahrenheit to Celsius Converter ===
#
# Enter temperature in Fahrenheit: 98.6
#
# 98.6°F = 37.00°C
#
# --- Reference Temperatures ---
#   Water freezes: 32°F = 0°C
#   Room temp:     68°F ≈ 20°C
#   Body temp:     98.6°F ≈ 37°C
#   Water boils:   212°F = 100°C


# ===========================================================================
# Additional Example: Celsius to Fahrenheit (reverse)
# ===========================================================================

def celsius_to_fahrenheit():
    """
    Reverse conversion: Celsius to Fahrenheit
    Formula: F = C * 9/5 + 32
    """
    print("=== Celsius to Fahrenheit Converter ===\n")
    
    celsius = float(input("Enter temperature in Celsius: "))
    
    # Formula: F = C * 9/5 + 32
    fahrenheit = celsius * 9 / 5 + 32
    
    print(f"\n{celsius}°C = {fahrenheit:.2f}°F")


# ===========================================================================
# Example: Demonstrating all arithmetic operators
# ===========================================================================

def demonstrate_operators():
    """
    Comprehensive demonstration of all arithmetic operators.
    """
    print("=== Arithmetic Operators Demonstration ===\n")
    
    a = 17
    b = 5
    
    print(f"Given: a = {a}, b = {b}\n")
    
    # Basic operations
    print("Basic Operations:")
    print(f"  a + b  = {a} + {b} = {a + b}")      # Addition
    print(f"  a - b  = {a} - {b} = {a - b}")      # Subtraction
    print(f"  a * b  = {a} * {b} = {a * b}")      # Multiplication
    
    # Division operations
    print("\nDivision Operations:")
    print(f"  a / b  = {a} / {b} = {a / b}")      # Float division
    print(f"  a // b = {a} // {b} = {a // b}")    # Integer division
    print(f"  a % b  = {a} % {b} = {a % b}")      # Modulo (remainder)
    
    # Verify: dividend = divisor * quotient + remainder
    quotient = a // b
    remainder = a % b
    print(f"\n  Verification: {a} = {b} * {quotient} + {remainder}")
    print(f"                {a} = {b * quotient} + {remainder}")
    print(f"                {a} = {b * quotient + remainder} ✓")
    
    # Exponentiation
    print("\nExponentiation:")
    print(f"  b ** 2 = {b} ** 2 = {b ** 2}")      # Square
    print(f"  b ** 3 = {b} ** 3 = {b ** 3}")      # Cube
    print(f"  2 ** 10 = {2 ** 10}")               # Powers of 2
    
    # Negative numbers
    print("\nWith negative numbers:")
    print(f"  -17 // 5 = {-17 // 5}")   # Floor division (toward negative infinity!)
    print(f"  -17 % 5 = {-17 % 5}")     # Modulo with negatives


def demonstrate_precedence():
    """
    Shows operator precedence in action.
    """
    print("=== Operator Precedence Demonstration ===\n")
    
    # Without parentheses
    result1 = 2 + 3 * 4
    print(f"2 + 3 * 4 = {result1}")
    print("  (Multiplication happens first: 3*4=12, then 2+12=14)\n")
    
    # With parentheses
    result2 = (2 + 3) * 4
    print(f"(2 + 3) * 4 = {result2}")
    print("  (Parentheses first: 2+3=5, then 5*4=20)\n")
    
    # Mixed operations
    result3 = 10 - 6 / 2
    print(f"10 - 6 / 2 = {result3}")
    print("  (Division first: 6/2=3.0, then 10-3.0=7.0)\n")
    
    # Exponentiation is right-associative
    result4 = 2 ** 3 ** 2
    print(f"2 ** 3 ** 2 = {result4}")
    print("  (Evaluated right-to-left: 3**2=9, then 2**9=512)\n")
    
    # Complex expression
    a, b, c = 10, 5, 2
    result5 = a + b * c ** 2 - a / b
    print(f"With a={a}, b={b}, c={c}:")
    print(f"a + b * c ** 2 - a / b = {result5}")
    print("  Step 1: c ** 2 = 4")
    print("  Step 2: b * 4 = 20")
    print("  Step 3: a / b = 2.0")
    print("  Step 4: 10 + 20 - 2.0 = 28.0")


def demonstrate_modulo_uses():
    """
    Practical applications of the modulo operator.
    """
    print("=== Practical Uses of Modulo (%) ===\n")
    
    # Check even/odd
    print("1. Checking Even/Odd:")
    for num in [4, 7, 10, 15, 22]:
        if num % 2 == 0:
            print(f"  {num} is even (remainder when ÷2 is 0)")
        else:
            print(f"  {num} is odd (remainder when ÷2 is 1)")
    
    # Extract last digit
    print("\n2. Extracting Last Digit:")
    number = 12345
    last_digit = number % 10
    print(f"  Last digit of {number} is {last_digit}")
    
    # Clock arithmetic (12-hour clock)
    print("\n3. Clock Arithmetic:")
    hour = 14  # 2 PM in 24-hour format
    hour_12 = hour % 12
    print(f"  {hour}:00 in 24-hour = {hour_12}:00 PM")
    
    hour = 23  # 11 PM
    hour_12 = hour % 12
    print(f"  {hour}:00 in 24-hour = {hour_12}:00 PM")
    
    # Check divisibility
    print("\n4. Divisibility Check:")
    num = 144
    print(f"  Is {num} divisible by 12? {num % 12 == 0}")
    print(f"  Is {num} divisible by 7? {num % 7 == 0}")
    
    # Wrap around (cyclic)
    print("\n5. Wrap Around (Cyclic Behavior):")
    print("  Days of week (0=Mon, 6=Sun):")
    today = 5  # Friday
    days_later = 10
    future_day = (today + days_later) % 7
    print(f"  Today is day {today}, in {days_later} days it will be day {future_day}")


"""
==============================================================================
PRACTICE PROBLEMS
==============================================================================

EASY (Problems 1-4):
"""

def practice_1_simple_calculator():
    """
    EASY - Problem 1: Simple Calculator
    Ask for two numbers.
    Display their sum, difference, product, and quotient.
    
    Example:
    Enter first number: 15
    Enter second number: 4
    
    15 + 4 = 19
    15 - 4 = 11
    15 * 4 = 60
    15 / 4 = 3.75
    """
    # YOUR CODE HERE
    pass


def practice_2_area_rectangle():
    """
    EASY - Problem 2: Rectangle Area
    Ask for the length and width of a rectangle.
    Calculate and display the area and perimeter.
    
    Example:
    Enter length: 10
    Enter width: 5
    
    Area: 50 square units
    Perimeter: 30 units
    """
    # YOUR CODE HERE
    pass


def practice_3_average():
    """
    EASY - Problem 3: Calculate Average
    Ask for three test scores.
    Calculate and display the average to 2 decimal places.
    
    Example:
    Enter score 1: 85
    Enter score 2: 92
    Enter score 3: 78
    
    Average: 85.00
    """
    # YOUR CODE HERE
    pass


def practice_4_percentage():
    """
    EASY - Problem 4: Percentage Calculator
    Ask for a part and a whole.
    Calculate what percentage the part is of the whole.
    
    Example:
    Enter the part: 35
    Enter the whole: 200
    
    35 is 17.50% of 200
    """
    # YOUR CODE HERE
    pass


"""
MEDIUM (Problems 5-7):
"""

def practice_5_time_converter():
    """
    MEDIUM - Problem 5: Time Converter
    Ask for a number of minutes.
    Convert to hours and remaining minutes.
    
    Example:
    Enter total minutes: 150
    
    150 minutes = 2 hours and 30 minutes
    
    Hint: Use // and %
    """
    # YOUR CODE HERE
    pass


def practice_6_change_calculator():
    """
    MEDIUM - Problem 6: Change Calculator
    Ask for a number of cents (0-99).
    Calculate the minimum coins needed using quarters (25), dimes (10), 
    nickels (5), and pennies (1).
    
    Example:
    Enter cents: 87
    
    87 cents = 3 quarters, 1 dime, 0 nickels, 2 pennies
    
    Hint: Use // and % repeatedly
    """
    # YOUR CODE HERE
    pass


def practice_7_compound_interest():
    """
    MEDIUM - Problem 7: Compound Interest Calculator
    Ask for principal, rate (as percentage), and years.
    Calculate final amount using: A = P * (1 + r/100)^n
    
    Example:
    Enter principal: 1000
    Enter annual interest rate (%): 5
    Enter number of years: 10
    
    After 10 years: $1,628.89
    Interest earned: $628.89
    """
    # YOUR CODE HERE
    pass


"""
HARD (Problems 8-10):
"""

def practice_8_digit_operations():
    """
    HARD - Problem 8: Digit Operations
    Ask for a 3-digit number.
    Extract and display each digit.
    Calculate the sum and product of digits.
    
    Example:
    Enter a 3-digit number: 472
    
    Hundreds digit: 4
    Tens digit: 7
    Units digit: 2
    
    Sum of digits: 13
    Product of digits: 56
    
    Hint: Use // and % with 10 and 100
    """
    # YOUR CODE HERE
    pass


def practice_9_unit_converter_suite():
    """
    HARD - Problem 9: Complete Unit Converter
    Ask for a value and show conversions for:
    
    Length (user enters meters):
    - Kilometers, Centimeters, Millimeters
    - Feet (1 m = 3.28084 ft), Inches, Miles
    
    Display all to 4 decimal places.
    
    Example:
    Enter length in meters: 100
    
    100 meters is:
      0.1000 kilometers
      10000.0000 centimeters
      100000.0000 millimeters
      328.0840 feet
      3937.0080 inches
      0.0621 miles
    """
    # YOUR CODE HERE
    pass


def practice_10_quadratic_formula():
    """
    HARD - Problem 10: Quadratic Formula Calculator
    Solve ax² + bx + c = 0 using the quadratic formula:
    x = (-b ± √(b²-4ac)) / 2a
    
    Ask for a, b, c.
    Calculate and display both solutions.
    
    Note: This may have no real solution if b²-4ac < 0.
    For now, assume user enters valid values.
    
    Example:
    Enter a: 1
    Enter b: -5
    Enter c: 6
    
    Equation: 1x² + -5x + 6 = 0
    Solutions: x = 3.00 or x = 2.00
    
    Hint: Use ** 0.5 for square root, or import math and use math.sqrt()
    """
    # YOUR CODE HERE
    pass


"""
==============================================================================
SOLUTIONS
==============================================================================
"""

def solution_1_simple_calculator():
    """Solution for Problem 1"""
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    
    print(f"\n{num1} + {num2} = {num1 + num2}")
    print(f"{num1} - {num2} = {num1 - num2}")
    print(f"{num1} * {num2} = {num1 * num2}")
    print(f"{num1} / {num2} = {num1 / num2}")


def solution_2_area_rectangle():
    """Solution for Problem 2"""
    length = float(input("Enter length: "))
    width = float(input("Enter width: "))
    
    area = length * width
    perimeter = 2 * (length + width)
    
    print(f"\nArea: {area} square units")
    print(f"Perimeter: {perimeter} units")


def solution_3_average():
    """Solution for Problem 3"""
    score1 = float(input("Enter score 1: "))
    score2 = float(input("Enter score 2: "))
    score3 = float(input("Enter score 3: "))
    
    average = (score1 + score2 + score3) / 3
    
    print(f"\nAverage: {average:.2f}")


def solution_4_percentage():
    """Solution for Problem 4"""
    part = float(input("Enter the part: "))
    whole = float(input("Enter the whole: "))
    
    percentage = (part / whole) * 100
    
    print(f"\n{part} is {percentage:.2f}% of {whole}")


def solution_5_time_converter():
    """Solution for Problem 5"""
    total_minutes = int(input("Enter total minutes: "))
    
    hours = total_minutes // 60
    minutes = total_minutes % 60
    
    print(f"\n{total_minutes} minutes = {hours} hours and {minutes} minutes")


def solution_6_change_calculator():
    """Solution for Problem 6"""
    cents = int(input("Enter cents: "))
    
    original_cents = cents  # Save original for display
    
    quarters = cents // 25
    cents = cents % 25  # Remaining after quarters
    
    dimes = cents // 10
    cents = cents % 10   # Remaining after dimes
    
    nickels = cents // 5
    cents = cents % 5    # Remaining after nickels
    
    pennies = cents      # Everything left is pennies
    
    print(f"\n{original_cents} cents = ", end="")
    print(f"{quarters} quarters, {dimes} dimes, {nickels} nickels, {pennies} pennies")


def solution_7_compound_interest():
    """Solution for Problem 7"""
    principal = float(input("Enter principal: "))
    rate = float(input("Enter annual interest rate (%): "))
    years = int(input("Enter number of years: "))
    
    # A = P * (1 + r/100)^n
    amount = principal * (1 + rate/100) ** years
    interest = amount - principal
    
    print(f"\nAfter {years} years: ${amount:,.2f}")
    print(f"Interest earned: ${interest:,.2f}")


def solution_8_digit_operations():
    """Solution for Problem 8"""
    number = int(input("Enter a 3-digit number: "))
    
    # Extract digits
    units = number % 10           # Rightmost digit
    tens = (number // 10) % 10    # Middle digit
    hundreds = number // 100      # Leftmost digit
    
    # Calculate sum and product
    digit_sum = hundreds + tens + units
    digit_product = hundreds * tens * units
    
    print(f"\nHundreds digit: {hundreds}")
    print(f"Tens digit: {tens}")
    print(f"Units digit: {units}")
    print(f"\nSum of digits: {digit_sum}")
    print(f"Product of digits: {digit_product}")


def solution_9_unit_converter_suite():
    """Solution for Problem 9"""
    meters = float(input("Enter length in meters: "))
    
    # Metric conversions
    kilometers = meters / 1000
    centimeters = meters * 100
    millimeters = meters * 1000
    
    # Imperial conversions
    feet = meters * 3.28084
    inches = feet * 12
    miles = meters / 1609.344
    
    print(f"\n{meters} meters is:")
    print(f"  {kilometers:.4f} kilometers")
    print(f"  {centimeters:.4f} centimeters")
    print(f"  {millimeters:.4f} millimeters")
    print(f"  {feet:.4f} feet")
    print(f"  {inches:.4f} inches")
    print(f"  {miles:.4f} miles")


def solution_10_quadratic_formula():
    """Solution for Problem 10"""
    import math
    
    print("Solve ax² + bx + c = 0")
    a = float(input("Enter a: "))
    b = float(input("Enter b: "))
    c = float(input("Enter c: "))
    
    # Calculate discriminant
    discriminant = b**2 - 4*a*c
    
    print(f"\nEquation: {a}x² + {b}x + {c} = 0")
    
    if discriminant < 0:
        print("No real solutions (discriminant < 0)")
    elif discriminant == 0:
        x = -b / (2*a)
        print(f"One solution: x = {x:.2f}")
    else:
        x1 = (-b + math.sqrt(discriminant)) / (2*a)
        x2 = (-b - math.sqrt(discriminant)) / (2*a)
        print(f"Solutions: x = {x1:.2f} or x = {x2:.2f}")


"""
==============================================================================
HANDOUT ANSWER K: TWO NUMBER OPERATIONS (Sum, Difference, Product, Quotient)
==============================================================================
"""

def two_number_operations():
    """
    HANDOUT ANSWER K:
    Ask user for two numbers and print formatted results showing:
    - Sum
    - Difference
    - Product
    - Quotient (float division)
    - Integer quotient
    - Remainder (modulo)
    """
    print("=== Two Number Calculator ===\n")
    
    # Get input
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    
    print("\n" + "=" * 40)
    print("RESULTS")
    print("=" * 40)
    
    # Sum
    print(f"\nAddition:")
    print(f"  {num1} + {num2} = {num1 + num2}")
    
    # Difference
    print(f"\nSubtraction:")
    print(f"  {num1} - {num2} = {num1 - num2}")
    
    # Product
    print(f"\nMultiplication:")
    print(f"  {num1} × {num2} = {num1 * num2}")
    
    # Division explanation
    print(f"\nDivision:")
    print(f"  Float division (/):")
    print(f"    {num1} / {num2} = {num1 / num2}")
    print(f"  Integer division (//):")
    print(f"    {num1} // {num2} = {num1 // num2}")
    print(f"  Remainder/Modulo (%):")
    print(f"    {num1} % {num2} = {num1 % num2}")
    
    print("\n" + "=" * 40)
    print("EXPLANATION: Integer vs Float Division")
    print("=" * 40)
    print("""
  Float division (/) ALWAYS returns a decimal (float).
    Example: 7 / 2 = 3.5
    
  Integer division (//) returns the quotient without remainder.
    Example: 7 // 2 = 3 (drops the .5)
    
  Modulo (%) returns the REMAINDER after division.
    Example: 7 % 2 = 1 (because 7 = 2*3 + 1)
    
  Relationship: dividend = divisor * quotient + remainder
    7 = 2 * 3 + 1  ✓
""")


"""
==============================================================================
COMMON MISTAKES AND DEBUGGING TIPS
==============================================================================

MISTAKE 1: Confusing / and //
    7 / 2   # = 3.5 (float division)
    7 // 2  # = 3 (integer division)
    
    Always use / unless you specifically need integer division

MISTAKE 2: Order of operations errors
    # Wrong: temperature conversion without parentheses
    celsius = fahrenheit - 32 * 5 / 9  # WRONG!
    
    # Right: use parentheses
    celsius = (fahrenheit - 32) * 5 / 9  # Correct!

MISTAKE 3: Integer division with negatives
    -7 // 2  # = -4 (not -3!)
    # Floor division goes toward negative infinity
    
MISTAKE 4: Forgetting to convert input
    age = input("Age: ")
    days = age * 365  # "25" * 365 = "252525..." (string repetition!)
    
    # Fix:
    age = int(input("Age: "))
    days = age * 365  # 25 * 365 = 9125

MISTAKE 5: Float precision issues
    0.1 + 0.2  # = 0.30000000000000004 (not exactly 0.3!)
    
    # For currency, consider using cents (integers) or the decimal module

DEBUGGING TIP: Print intermediate values
    # Instead of:
    result = (a + b * c) / (d - e)
    
    # Debug with:
    step1 = b * c
    print(f"b * c = {step1}")
    step2 = a + step1
    print(f"a + b*c = {step2}")
    step3 = d - e
    print(f"d - e = {step3}")
    result = step2 / step3
    print(f"result = {result}")

==============================================================================
END-OF-CHAPTER MINI-PROJECT: COMPLETE UNIT CONVERTER
==============================================================================

PROJECT SPECIFICATION:
Create a comprehensive unit converter that handles multiple types of conversions.

Requirements:
1. Create separate functions for:
   - Temperature (F↔C, C↔K)
   - Length (miles↔km, feet↔meters, inches↔cm)
   - Weight (pounds↔kg, ounces↔grams)
   - Time (hours↔minutes↔seconds)

2. Each conversion should:
   - Accept a value from the user
   - Perform the conversion both directions
   - Display results with appropriate precision

3. Create a main menu that lets the user choose which converter to use

4. Format all outputs professionally
"""

def mini_project_unit_converter():
    """
    Mini-project solution: Complete Unit Converter
    """
    
    def temperature_converter():
        """Handle temperature conversions"""
        print("\n=== Temperature Converter ===")
        print("Enter a temperature value:")
        temp = float(input("Value: "))
        print("\nFrom Fahrenheit:")
        c_from_f = (temp - 32) * 5/9
        print(f"  {temp}°F = {c_from_f:.2f}°C")
        
        print("\nFrom Celsius:")
        f_from_c = temp * 9/5 + 32
        k_from_c = temp + 273.15
        print(f"  {temp}°C = {f_from_c:.2f}°F")
        print(f"  {temp}°C = {k_from_c:.2f}K")
    
    def length_converter():
        """Handle length conversions"""
        print("\n=== Length Converter ===")
        value = float(input("Enter a length value: "))
        
        print(f"\nIf {value} is in miles:")
        print(f"  = {value * 1.60934:.4f} kilometers")
        
        print(f"\nIf {value} is in feet:")
        print(f"  = {value * 0.3048:.4f} meters")
        
        print(f"\nIf {value} is in inches:")
        print(f"  = {value * 2.54:.4f} centimeters")
    
    def weight_converter():
        """Handle weight conversions"""
        print("\n=== Weight Converter ===")
        value = float(input("Enter a weight value: "))
        
        print(f"\nIf {value} is in pounds:")
        print(f"  = {value * 0.453592:.4f} kilograms")
        
        print(f"\nIf {value} is in ounces:")
        print(f"  = {value * 28.3495:.4f} grams")
        
        print(f"\nIf {value} is in kilograms:")
        print(f"  = {value * 2.20462:.4f} pounds")
    
    def time_converter():
        """Handle time conversions"""
        print("\n=== Time Converter ===")
        value = float(input("Enter a time value: "))
        
        print(f"\nIf {value} is hours:")
        print(f"  = {value * 60:.2f} minutes")
        print(f"  = {value * 3600:.2f} seconds")
        
        print(f"\nIf {value} is minutes:")
        print(f"  = {value / 60:.4f} hours")
        print(f"  = {value * 60:.2f} seconds")
    
    # Main program
    print("=" * 50)
    print("     UNIVERSAL UNIT CONVERTER")
    print("=" * 50)
    
    while True:
        print("\nChoose a conversion type:")
        print("  1. Temperature")
        print("  2. Length")
        print("  3. Weight")
        print("  4. Time")
        print("  5. Exit")
        
        choice = input("\nEnter choice (1-5): ")
        
        if choice == "1":
            temperature_converter()
        elif choice == "2":
            length_converter()
        elif choice == "3":
            weight_converter()
        elif choice == "4":
            time_converter()
        elif choice == "5":
            print("\nThank you for using the Unit Converter!")
            break
        else:
            print("Invalid choice. Please enter 1-5.")


"""
==============================================================================
CHAPTER SUMMARY
==============================================================================

Key Concepts Learned:
1. All arithmetic operators: +, -, *, /, //, %, **
2. Integer division (//) vs float division (/)
3. Modulo (%) for remainders and cyclic operations
4. Operator precedence (PEMDAS)
5. Numeric formatting with f-strings
6. Unit conversion formulas and patterns

Handout Answers Covered:
- B) Age in years → minutes
- C) Fahrenheit → Celsius
- J) Age in years → days
- K) Two number operations with division explanation

Next Chapter Preview:
We'll explore control flow - if/else statements, for loops, and while loops,
which will allow us to make decisions and repeat actions in our programs.

==============================================================================
"""

if __name__ == "__main__":
    print("=" * 70)
    print("CHAPTER 3: ARITHMETIC OPERATIONS AND UNIT CONVERSIONS")
    print("=" * 70)
    print()
    
    print("--- Demonstrating Arithmetic Operators ---")
    demonstrate_operators()
    print()
    
    print("--- Demonstrating Operator Precedence ---")
    demonstrate_precedence()
    print()
    
    print("--- Demonstrating Modulo Uses ---")
    demonstrate_modulo_uses()
    print()
    
    print("=" * 70)
    print("Interactive programs available (call these functions):")
    print("  age_to_minutes()         - Handout B")
    print("  age_to_days()            - Handout J")
    print("  fahrenheit_to_celsius()  - Handout C")
    print("  two_number_operations()  - Handout K")
    print("  mini_project_unit_converter()")
    print("=" * 70)
