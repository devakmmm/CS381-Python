"""
==============================================================================
CHAPTER 1: INTRODUCTION TO PROGRAMMING, IDLE, AND PYTHON BASICS
==============================================================================

LEARNING OBJECTIVES:
By the end of this chapter, you will be able to:
1. Explain what a program is and how computers execute instructions
2. Set up and use IDLE (Python's built-in IDE)
3. Create, save, and run Python files
4. Understand the difference between the interactive shell and script mode
5. Write and execute your first Python programs
6. Use VS Code as an alternative development environment

==============================================================================
THEORY NOTES: WHAT IS A PROGRAM?
==============================================================================

A PROGRAM is a sequence of instructions that tells a computer what to do.

Think of it like a recipe:
- A recipe tells a cook what steps to follow to make a dish
- A program tells a computer what steps to follow to complete a task

KEY INSIGHT: Computers are incredibly fast but incredibly literal. They do
EXACTLY what you tell them - nothing more, nothing less. If your instructions
are wrong or ambiguous, the computer won't "figure out what you meant."

THE COMPUTER MODEL (Mental Framework):
┌─────────────────────────────────────────────────────────────────────────┐
│                         THE COMPUTER                                     │
│                                                                          │
│   ┌─────────┐    ┌─────────────┐    ┌──────────┐    ┌─────────┐        │
│   │  INPUT  │───▶│   MEMORY    │───▶│ PROCESS  │───▶│ OUTPUT  │        │
│   │(keyboard│    │ (variables, │    │  (CPU    │    │(screen, │        │
│   │ mouse,  │    │   data)     │    │executes  │    │ files)  │        │
│   │ files)  │    │             │    │  code)   │    │         │        │
│   └─────────┘    └─────────────┘    └──────────┘    └─────────┘        │
│                                           │                              │
│                                     ┌─────┴─────┐                       │
│                                     │  CONTROL  │                       │
│                                     │(program   │                       │
│                                     │ logic)    │                       │
│                                     └───────────┘                       │
└─────────────────────────────────────────────────────────────────────────┘

Python Equivalents:
- INPUT:   input() function, reading files
- MEMORY:  Variables (e.g., name = "Alice", age = 25)
- PROCESS: Calculations, operations (e.g., age + 1)
- OUTPUT:  print() function, writing files
- CONTROL: if/else, loops (for, while), function calls

==============================================================================
THEORY NOTES: IDLE - THE PYTHON IDE
==============================================================================

IDLE = Integrated Development and Learning Environment

IDLE comes bundled with Python and provides:
1. An interactive shell for experimenting
2. A text editor for writing programs
3. Syntax highlighting (colors for different code parts)
4. Basic debugging tools

TWO MODES IN IDLE:

1. INTERACTIVE MODE (Shell Window):
   - Shows >>> prompt
   - Type code, press Enter, see result immediately
   - Great for quick experiments
   - Code is NOT saved
   
   Example session:
   >>> 2 + 2
   4
   >>> print("Hello!")
   Hello!
   >>> name = "Alice"
   >>> print(name)
   Alice

2. SCRIPT MODE (Editor Window):
   - Write multiple lines of code
   - Save as .py file
   - Run entire program with F5
   - Code IS saved
   - This is how "real" programs are written

HOW TO CREATE A FILE IN IDLE:
1. Open IDLE
2. Click File → New File (or Ctrl+N / Cmd+N)
3. A new empty editor window opens
4. Type your code
5. Save: File → Save (or Ctrl+S / Cmd+S)
6. Give it a name ending in .py (e.g., my_program.py)

HOW TO RUN WITH F5:
1. With your .py file open in the editor
2. Press F5 (or Run → Run Module)
3. IDLE will ask you to save first if you haven't
4. Output appears in the Shell window

COMMON BEGINNER CONFUSION:
- Typing code in the Shell (>>>) does NOT save it
- You must use File → New File to create a saveable program
- The Shell is for testing; the Editor is for building

==============================================================================
THEORY NOTES: VS CODE AS AN ALTERNATIVE
==============================================================================

VS Code (Visual Studio Code) is a popular free code editor that many
professional developers prefer over IDLE.

Advantages of VS Code:
- More powerful features (autocomplete, debugging, Git integration)
- Works with many languages, not just Python
- Large extension marketplace
- Better for larger projects

To use VS Code with Python:
1. Download VS Code from https://code.visualstudio.com/
2. Install the Python extension (search "Python" in Extensions)
3. Open your .py file
4. Click the Play button (▶) to run, or right-click → "Run Python File"

For THIS course, IDLE is perfectly fine. Use whatever you're comfortable with.

==============================================================================
WORKED EXAMPLES
==============================================================================
"""

# Example 1: The simplest Python program
# This is a comment - Python ignores everything after #
# Comments explain code to humans

print("Hello, World!")  # This prints text to the screen

# Expected output:
# Hello, World!


# Example 2: Multiple print statements
# Python executes lines from top to bottom, in order

print("Line 1")
print("Line 2")
print("Line 3")

# Expected output:
# Line 1
# Line 2
# Line 3


# Example 3: Using the interactive shell concept
# When you type these in the shell, you see immediate results

result = 2 + 2  # This stores 4 in a variable called 'result'
print(result)   # This displays what's in 'result'

# Expected output:
# 4


# Example 4: Your first real program - A greeting
# This demonstrates input and output working together

def greeting_program():
    """
    A simple program that greets the user by name.
    Demonstrates: input(), print(), variables, string concatenation
    """
    print("=== Welcome to my first program! ===")
    name = input("What is your name? ")  # Waits for user to type something
    print("Hello, " + name + "!")        # Combines strings with +
    print("Nice to meet you!")

# Expected sample run:
# === Welcome to my first program! ===
# What is your name? Alice
# Hello, Alice!
# Nice to meet you!


# Example 5: Step-by-step execution trace
# Understanding exactly what happens when code runs

def trace_example():
    """
    This example shows step-by-step what Python does.
    """
    # Step 1: Python sees this print, executes it
    print("Starting the program...")
    
    # Step 2: Python creates variable 'x', stores value 10
    x = 10
    print(f"After step 2: x = {x}")  # Tracing output
    
    # Step 3: Python creates variable 'y', stores value 20
    y = 20
    print(f"After step 3: y = {y}")  # Tracing output
    
    # Step 4: Python calculates x + y (10 + 20 = 30), stores in 'total'
    total = x + y
    print(f"After step 4: total = {total}")  # Tracing output
    
    # Step 5: Python prints the final message
    print(f"The sum of {x} and {y} is {total}")

# Expected output:
# Starting the program...
# After step 2: x = 10
# After step 3: y = 20
# After step 4: total = 30
# The sum of 10 and 20 is 30


"""
==============================================================================
PRACTICE PROBLEMS
==============================================================================

EASY (Problems 1-4):
"""

def practice_1_hello_world():
    """
    EASY - Problem 1: Hello World
    Write a program that prints "Hello, World!" to the screen.
    This is the traditional first program in any language.
    """
    # YOUR CODE HERE
    pass  # Remove this and write your code


def practice_2_three_lines():
    """
    EASY - Problem 2: Three Lines
    Write a program that prints your name, your favorite color,
    and your favorite number on three separate lines.
    """
    # YOUR CODE HERE
    pass


def practice_3_simple_math():
    """
    EASY - Problem 3: Simple Math Display
    Create variables for the numbers 7 and 3.
    Print their sum.
    
    Expected output format:
    7 + 3 = 10
    """
    # YOUR CODE HERE
    pass


def practice_4_greeting():
    """
    EASY - Problem 4: Personal Greeting
    Ask the user for their name using input().
    Print a greeting that includes their name.
    
    Example run:
    Enter your name: Bob
    Welcome, Bob! Have a great day!
    """
    # YOUR CODE HERE
    pass


"""
MEDIUM (Problems 5-7):
"""

def practice_5_madlib():
    """
    MEDIUM - Problem 5: Simple Mad Lib
    Ask the user for:
    - A name
    - An adjective (describing word like "happy", "blue", "tall")
    - A noun (thing like "cat", "car", "pizza")
    
    Then print a silly sentence using all three.
    
    Example run:
    Enter a name: Fred
    Enter an adjective: slimy
    Enter a noun: bicycle
    Fred rode a slimy bicycle to the store!
    """
    # YOUR CODE HERE
    pass


def practice_6_echo_machine():
    """
    MEDIUM - Problem 6: Echo Machine
    Ask the user for a message.
    Print that message 3 times, each time on its own line.
    Number each echo.
    
    Example run:
    Enter a message: Hello
    Echo 1: Hello
    Echo 2: Hello
    Echo 3: Hello
    """
    # YOUR CODE HERE
    pass


def practice_7_ascii_art():
    """
    MEDIUM - Problem 7: Simple ASCII Art
    Print a simple shape using characters.
    Make a small house like this:
    
       /\\
      /  \\
     /    \\
    +------+
    |      |
    |  []  |
    +------+
    
    Hint: Use multiple print statements.
    """
    # YOUR CODE HERE
    pass


"""
HARD (Problems 8-10):
"""

def practice_8_receipt():
    """
    HARD - Problem 8: Receipt Generator
    Ask the user for:
    - Item name
    - Item price (just type it as a number)
    - Quantity
    
    Print a formatted receipt showing the total.
    
    Example run:
    Item name: Apple
    Price: 0.99
    Quantity: 5
    
    ===== RECEIPT =====
    Item: Apple
    Price: $0.99
    Qty: 5
    -------------------
    Total: $4.95
    ===================
    
    Hint: You'll need to convert price to float and quantity to int
    """
    # YOUR CODE HERE
    pass


def practice_9_profile_card():
    """
    HARD - Problem 9: User Profile Card
    Ask the user for their:
    - Full name
    - Age
    - City
    - Hobby
    
    Create a nicely formatted "profile card" with borders.
    
    Example output:
    +-------------------------+
    |     USER PROFILE        |
    +-------------------------+
    | Name:  Alice Smith      |
    | Age:   25               |
    | City:  New York         |
    | Hobby: Reading          |
    +-------------------------+
    
    Challenge: Try to make the box width adjust to content (optional)
    """
    # YOUR CODE HERE
    pass


def practice_10_calculator_preview():
    """
    HARD - Problem 10: Calculator Preview
    Ask the user for two numbers.
    Display ALL basic operations without doing conditions yet:
    - Addition
    - Subtraction  
    - Multiplication
    - Division
    
    Example run:
    Enter first number: 10
    Enter second number: 3
    
    Calculator Results:
    10 + 3 = 13
    10 - 3 = 7
    10 * 3 = 30
    10 / 3 = 3.3333333333333335
    """
    # YOUR CODE HERE
    pass


"""
==============================================================================
SOLUTIONS
==============================================================================
"""

def solution_1_hello_world():
    """Solution for Problem 1"""
    print("Hello, World!")


def solution_2_three_lines():
    """Solution for Problem 2"""
    print("Alice")           # Name
    print("Blue")            # Favorite color
    print("7")               # Favorite number


def solution_3_simple_math():
    """Solution for Problem 3"""
    num1 = 7
    num2 = 3
    total = num1 + num2
    print(f"{num1} + {num2} = {total}")
    # Alternative without f-string:
    # print(str(num1) + " + " + str(num2) + " = " + str(total))


def solution_4_greeting():
    """Solution for Problem 4"""
    name = input("Enter your name: ")
    print(f"Welcome, {name}! Have a great day!")


def solution_5_madlib():
    """Solution for Problem 5"""
    name = input("Enter a name: ")
    adjective = input("Enter an adjective: ")
    noun = input("Enter a noun: ")
    print(f"{name} rode a {adjective} {noun} to the store!")


def solution_6_echo_machine():
    """Solution for Problem 6"""
    message = input("Enter a message: ")
    print(f"Echo 1: {message}")
    print(f"Echo 2: {message}")
    print(f"Echo 3: {message}")


def solution_7_ascii_art():
    """Solution for Problem 7"""
    print("   /\\")
    print("  /  \\")
    print(" /    \\")
    print("+------+")
    print("|      |")
    print("|  []  |")
    print("+------+")


def solution_8_receipt():
    """Solution for Problem 8"""
    item_name = input("Item name: ")
    price = float(input("Price: "))
    quantity = int(input("Quantity: "))
    
    total = price * quantity
    
    print()
    print("===== RECEIPT =====")
    print(f"Item: {item_name}")
    print(f"Price: ${price:.2f}")
    print(f"Qty: {quantity}")
    print("-------------------")
    print(f"Total: ${total:.2f}")
    print("===================")


def solution_9_profile_card():
    """Solution for Problem 9"""
    name = input("Full name: ")
    age = input("Age: ")
    city = input("City: ")
    hobby = input("Hobby: ")
    
    print("+-------------------------+")
    print("|     USER PROFILE        |")
    print("+-------------------------+")
    print(f"| Name:  {name:<16}|")
    print(f"| Age:   {age:<16}|")
    print(f"| City:  {city:<16}|")
    print(f"| Hobby: {hobby:<16}|")
    print("+-------------------------+")


def solution_10_calculator_preview():
    """Solution for Problem 10"""
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    
    print()
    print("Calculator Results:")
    print(f"{num1} + {num2} = {num1 + num2}")
    print(f"{num1} - {num2} = {num1 - num2}")
    print(f"{num1} * {num2} = {num1 * num2}")
    print(f"{num1} / {num2} = {num1 / num2}")


"""
==============================================================================
COMMON MISTAKES AND DEBUGGING TIPS
==============================================================================

MISTAKE 1: Forgetting to save before running
- Symptom: Old code runs instead of new code
- Fix: Always Ctrl+S before F5

MISTAKE 2: Typing code in the Shell instead of Editor
- Symptom: Code disappears after closing IDLE
- Fix: Use File → New File for permanent programs

MISTAKE 3: Missing parentheses on print
- Wrong: print "Hello"      (Python 2 style - doesn't work in Python 3)
- Right: print("Hello")

MISTAKE 4: Mismatched quotes
- Wrong: print("Hello')     (starts with " but ends with ')
- Right: print("Hello")     (both double) or print('Hello') (both single)

MISTAKE 5: Case sensitivity
- Wrong: Print("Hello")     (capital P)
- Right: print("Hello")     (lowercase p)
- Python is CASE SENSITIVE: print ≠ Print ≠ PRINT

MISTAKE 6: Forgetting input() returns a string
- Problem: Trying to do math with input directly
- age = input("Age: ")  # This is a STRING like "25", not number 25
- age = int(input("Age: "))  # Convert to integer

DEBUGGING TIP: When something doesn't work:
1. Read the error message carefully - it often tells you the line number
2. Check for typos
3. Make sure all parentheses and quotes match
4. Add print() statements to see what your variables contain
5. Try running the code one line at a time in the Shell

==============================================================================
END-OF-CHAPTER MINI-PROJECT: PERSONAL INTRODUCTION GENERATOR
==============================================================================

PROJECT SPECIFICATION:
Create a program that generates a formatted personal introduction.

Requirements:
1. Ask the user for:
   - First name
   - Last name
   - Age
   - Occupation
   - Favorite food
   
2. Generate a multi-line introduction that includes all this information
   in a creative, formatted way with a border/frame.

3. Include the current year and calculate birth year (approximately)

4. The output should look professional and be at least 10 lines.

Example output:
╔══════════════════════════════════════════════════════════════╗
║                    MEET YOUR NEW FRIEND!                      ║
╠══════════════════════════════════════════════════════════════╣
║  Name: Alice Johnson                                          ║
║  Age: 25 (born approximately 2001)                           ║
║  Occupation: Software Engineer                                ║
║                                                               ║
║  Fun Fact: Alice's favorite food is pizza!                   ║
║                                                               ║
║  Thanks for getting to know Alice!                           ║
╚══════════════════════════════════════════════════════════════╝
"""

def mini_project_introduction_generator():
    """
    Mini-project solution: Personal Introduction Generator
    """
    # Gather information
    print("=== Personal Introduction Generator ===\n")
    
    first_name = input("Enter your first name: ")
    last_name = input("Enter your last name: ")
    age = int(input("Enter your age: "))
    occupation = input("Enter your occupation: ")
    favorite_food = input("Enter your favorite food: ")
    
    # Calculate approximate birth year
    current_year = 2026  # Update this as needed
    birth_year = current_year - age
    
    # Generate the introduction
    full_name = first_name + " " + last_name
    
    print()
    print("╔" + "═" * 60 + "╗")
    print("║" + "MEET YOUR NEW FRIEND!".center(60) + "║")
    print("╠" + "═" * 60 + "╣")
    print("║  " + f"Name: {full_name}".ljust(58) + "║")
    print("║  " + f"Age: {age} (born approximately {birth_year})".ljust(58) + "║")
    print("║  " + f"Occupation: {occupation}".ljust(58) + "║")
    print("║" + " " * 60 + "║")
    print("║  " + f"Fun Fact: {first_name}'s favorite food is {favorite_food}!".ljust(58) + "║")
    print("║" + " " * 60 + "║")
    print("║  " + f"Thanks for getting to know {first_name}!".ljust(58) + "║")
    print("╚" + "═" * 60 + "╝")


"""
==============================================================================
CHAPTER SUMMARY
==============================================================================

Key Concepts Learned:
1. A program is a sequence of instructions for the computer
2. IDLE provides interactive (Shell) and script (Editor) modes
3. Save files with .py extension, run with F5
4. print() displays output, input() gets user input
5. The computer model: Input → Memory → Process → Output → Control

Next Chapter Preview:
We'll dive deeper into variables, data types, and how Python stores
different kinds of information (numbers, text, etc.)

==============================================================================
"""

# Main execution block - demonstrates how to structure runnable Python files
if __name__ == "__main__":
    print("=" * 70)
    print("CHAPTER 1: INTRODUCTION TO PROGRAMMING, IDLE, AND PYTHON BASICS")
    print("=" * 70)
    print()
    
    # Run the demonstrations
    print("--- Example 4: Greeting Program ---")
    greeting_program()
    print()
    
    print("--- Example 5: Trace Example ---")
    trace_example()
    print()
    
    print("--- Running Solution Examples ---")
    print("\nSolution 1 (Hello World):")
    solution_1_hello_world()
    
    print("\nSolution 2 (Three Lines):")
    solution_2_three_lines()
    
    print("\nSolution 3 (Simple Math):")
    solution_3_simple_math()
    
    print("\nSolution 7 (ASCII Art):")
    solution_7_ascii_art()
    
    print()
    print("=" * 70)
    print("To run interactive examples (4, 5, 6, 8, 9, 10), call them directly:")
    print("  solution_4_greeting()")
    print("  mini_project_introduction_generator()")
    print("=" * 70)
