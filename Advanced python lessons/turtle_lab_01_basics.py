"""
==============================================================================
TURTLE LAB 01: BASICS - MOVEMENT AND PEN CONTROL
==============================================================================

LEARNING OBJECTIVES:
By the end of this lab, you will be able to:
1. Understand what the turtle module is and how to use it
2. Use basic movement commands: forward, backward, right, left
3. Control the pen: penup, pendown, pencolor, pensize
4. Position the turtle: goto, setx, sety, home
5. Control drawing speed and screen appearance

==============================================================================
HANDOUT ANSWERS COVERED:
==============================================================================
- E) Turtle commands: penup/pendown/forward/back/right/left explanation
- F) Predict and explain the dashed line program

==============================================================================
THEORY NOTES: WHAT IS TURTLE GRAPHICS?
==============================================================================

TURTLE GRAPHICS is a way to create drawings using a "turtle" that moves
around the screen. Think of it as a robot holding a pen:

- The turtle starts in the CENTER of the screen, facing RIGHT (East)
- When you give commands, the turtle moves and draws
- pendown() means the pen touches the paper (draws as it moves)
- penup() means the pen is lifted (moves without drawing)

COORDINATE SYSTEM:
                        +Y (up)
                          │
                          │
          (-x, +y)        │        (+x, +y)
                          │
    -X ───────────────────┼─────────────────── +X (right)
                          │
          (-x, -y)        │        (+x, -y)
                          │
                        -Y (down)

    - Center is (0, 0)
    - Positive X is to the right
    - Positive Y is up
    - Default window is typically 800x600 pixels

ANGLES:
    - 0° (or 360°) = facing RIGHT (East)
    - 90° = facing UP (North)
    - 180° = facing LEFT (West)
    - 270° = facing DOWN (South)
    
    - right(angle) turns CLOCKWISE
    - left(angle) turns COUNTER-CLOCKWISE

==============================================================================
HANDOUT ANSWER E: TURTLE COMMAND EXPLANATIONS
==============================================================================

MOVEMENT COMMANDS:
┌─────────────────┬────────────────────────────────────────────────────────┐
│ Command         │ What it does                                           │
├─────────────────┼────────────────────────────────────────────────────────│
│ forward(d)      │ Move forward d pixels in the direction turtle faces    │
│ backward(d)     │ Move backward d pixels (opposite direction)            │
│ right(angle)    │ Turn clockwise by angle degrees                        │
│ left(angle)     │ Turn counter-clockwise by angle degrees                │
└─────────────────┴────────────────────────────────────────────────────────┘

    fd(100)   # Short for forward(100)
    bk(50)    # Short for backward(50)
    rt(90)    # Short for right(90)
    lt(45)    # Short for left(45)

PEN CONTROL COMMANDS:
┌─────────────────┬────────────────────────────────────────────────────────┐
│ Command         │ What it does                                           │
├─────────────────┼────────────────────────────────────────────────────────│
│ pendown()       │ Lower pen - turtle WILL draw when moving               │
│ penup()         │ Raise pen - turtle will NOT draw when moving           │
│ pencolor(c)     │ Set pen color ("red", "blue", "#FF0000", etc.)        │
│ pensize(w)      │ Set pen width in pixels                                │
└─────────────────┴────────────────────────────────────────────────────────┘

    pd()  # Short for pendown()
    pu()  # Short for penup()

MENTAL MODEL:
    Imagine holding a marker on a piece of paper:
    - pendown() = marker touches paper (draws as you move your hand)
    - penup() = lift marker up (can move hand without drawing)
    - forward(50) = move your hand forward 50 units
    - right(90) = rotate your body 90° clockwise (marker direction changes)

==============================================================================
HANDOUT ANSWER F: PREDICT THIS CODE
==============================================================================

    for i in range(10):
        pendown()
        forward(15)
        penup()
        forward(15)

PREDICTION:
This creates a DASHED LINE consisting of 10 dash-gap pairs.

Step-by-step trace:
┌───────────────────────────────────────────────────────────────────────────┐
│ Iteration │ Action                           │ Result                     │
├───────────┼──────────────────────────────────┼────────────────────────────│
│     0     │ pendown, forward(15)             │ Draw dash (15 pixels)      │
│           │ penup, forward(15)               │ Move gap (15 pixels)       │
├───────────┼──────────────────────────────────┼────────────────────────────│
│     1     │ pendown, forward(15)             │ Draw dash (15 pixels)      │
│           │ penup, forward(15)               │ Move gap (15 pixels)       │
├───────────┼──────────────────────────────────┼────────────────────────────│
│   ...     │ ... repeats 8 more times ...     │ ...                        │
├───────────┼──────────────────────────────────┼────────────────────────────│
│     9     │ pendown, forward(15)             │ Draw final dash            │
│           │ penup, forward(15)               │ Move final gap             │
└───────────────────────────────────────────────────────────────────────────┘

Final result:
    ━━━   ━━━   ━━━   ━━━   ━━━   ━━━   ━━━   ━━━   ━━━   ━━━
    
- Total length: 10 × (15 + 15) = 300 pixels
- 10 dashes, each 15 pixels long
- 10 gaps, each 15 pixels long

==============================================================================
CODE EXAMPLES
==============================================================================
"""

import turtle


def setup_turtle():
    """Set up the turtle with common settings."""
    t = turtle.Turtle()
    screen = turtle.Screen()
    screen.title("Turtle Lab 01: Basics")
    t.speed(3)  # 1=slow, 10=fast, 0=fastest
    return t, screen


def example_basic_movement():
    """
    Demonstrates basic turtle movement commands.
    Creates a simple path showing forward, backward, left, right.
    """
    t, screen = setup_turtle()
    
    # Add labels by positioning turtle
    t.penup()
    t.goto(-350, 250)
    t.pendown()
    t.write("Basic Movement Demo", font=("Arial", 16, "bold"))
    
    # Start position
    t.penup()
    t.goto(-200, 0)
    t.pendown()
    
    # Draw with labels
    t.pencolor("blue")
    t.pensize(3)
    
    # Forward
    t.write(" Start", font=("Arial", 10, "normal"))
    t.forward(100)
    t.write(" forward(100)", font=("Arial", 10, "normal"))
    
    # Turn and move
    t.left(90)
    t.write(" left(90)", font=("Arial", 10, "normal"))
    t.forward(50)
    t.write(" forward(50)", font=("Arial", 10, "normal"))
    
    # More turns
    t.right(45)
    t.write(" right(45)", font=("Arial", 10, "normal"))
    t.forward(70)
    
    # Backward
    t.pencolor("red")
    t.backward(30)
    t.write(" backward(30)", font=("Arial", 10, "normal"))
    
    t.hideturtle()
    
    print("Basic movement demo complete!")
    print("Close the window to continue...")
    screen.mainloop()


def example_pen_control():
    """
    Demonstrates pen control: penup, pendown, pencolor, pensize.
    """
    t, screen = setup_turtle()
    
    # Title
    t.penup()
    t.goto(-350, 250)
    t.write("Pen Control Demo", font=("Arial", 16, "bold"))
    
    # Demo penup/pendown
    t.goto(-300, 150)
    t.pendown()
    t.write("pendown: ", font=("Arial", 10, "normal"))
    t.forward(50)
    
    t.penup()
    t.forward(20)
    t.write("penup: ", font=("Arial", 10, "normal"))
    t.forward(50)  # No line drawn!
    
    t.pendown()
    t.write("pendown: ", font=("Arial", 10, "normal"))
    t.forward(50)
    
    # Demo colors
    t.penup()
    t.goto(-300, 50)
    t.pendown()
    
    colors = ["red", "orange", "green", "blue", "purple"]
    for color in colors:
        t.pencolor(color)
        t.forward(60)
    
    t.penup()
    t.goto(-300, 20)
    t.pencolor("black")
    t.write("Different pencolor() values", font=("Arial", 10, "normal"))
    
    # Demo pen sizes
    t.goto(-300, -50)
    t.pendown()
    
    for size in [1, 3, 5, 8, 12]:
        t.pensize(size)
        t.forward(60)
    
    t.penup()
    t.goto(-300, -80)
    t.pensize(1)
    t.write("Different pensize() values: 1, 3, 5, 8, 12", font=("Arial", 10, "normal"))
    
    t.hideturtle()
    
    print("Pen control demo complete!")
    screen.mainloop()


def example_dashed_line():
    """
    HANDOUT ANSWER F:
    The dashed line program from the handout.
    """
    t, screen = setup_turtle()
    
    # Title
    t.penup()
    t.goto(-350, 200)
    t.write("Dashed Line Demo (Handout F)", font=("Arial", 16, "bold"))
    t.goto(-350, 170)
    t.write("for i in range(10): pendown(), forward(15), penup(), forward(15)", 
            font=("Arial", 10, "italic"))
    
    # Position for dashed line
    t.goto(-250, 50)
    t.pencolor("blue")
    t.pensize(4)
    
    # THE HANDOUT CODE:
    for i in range(10):
        t.pendown()
        t.forward(15)  # Draw a dash
        t.penup()
        t.forward(15)  # Gap (no drawing)
    
    # Show what's happening with labels
    t.penup()
    t.goto(-250, -50)
    t.pencolor("black")
    t.pensize(1)
    t.write("↑ 10 dashes (15px each) + 10 gaps (15px each) = 300px total", 
            font=("Arial", 10, "normal"))
    
    # Draw scale
    t.goto(-250, -100)
    t.pendown()
    t.forward(300)
    t.penup()
    t.goto(-250, -115)
    t.write("0", font=("Arial", 8, "normal"))
    t.goto(35, -115)
    t.write("300px", font=("Arial", 8, "normal"))
    
    t.hideturtle()
    
    print("Dashed line demo complete!")
    print("This shows the result of the Handout F code.")
    screen.mainloop()


def example_positioning():
    """
    Demonstrates positioning commands: goto, setx, sety, home.
    """
    t, screen = setup_turtle()
    
    # Title
    t.penup()
    t.goto(-350, 250)
    t.write("Positioning Commands Demo", font=("Arial", 16, "bold"))
    
    # Draw coordinate axes for reference
    t.pencolor("lightgray")
    t.pensize(1)
    t.goto(-300, 0)
    t.pendown()
    t.goto(300, 0)  # X axis
    t.penup()
    t.goto(0, -200)
    t.pendown()
    t.goto(0, 200)  # Y axis
    t.penup()
    t.goto(5, 5)
    t.write("(0,0)", font=("Arial", 8, "normal"))
    
    # Demo goto
    t.penup()
    t.pencolor("blue")
    t.pensize(2)
    
    # goto(x, y) - move to specific coordinates
    t.goto(-150, 100)
    t.dot(10, "blue")
    t.write(" goto(-150, 100)", font=("Arial", 10, "normal"))
    
    t.pendown()
    t.goto(100, 100)
    t.dot(10, "blue")
    t.write(" goto(100, 100)", font=("Arial", 10, "normal"))
    
    # setx - only change x coordinate
    t.pencolor("red")
    t.goto(100, -50)
    t.dot(10, "red")
    t.setx(-100)  # Only x changes, y stays at -50
    t.dot(10, "red")
    t.penup()
    t.write(" setx(-100) - y unchanged", font=("Arial", 10, "normal"))
    
    # sety - only change y coordinate
    t.pendown()
    t.pencolor("green")
    t.goto(-200, -100)
    t.dot(10, "green")
    t.sety(50)  # Only y changes
    t.dot(10, "green")
    t.penup()
    t.write(" sety(50) - x unchanged", font=("Arial", 10, "normal"))
    
    # home() - return to (0, 0) facing right
    t.pendown()
    t.pencolor("purple")
    t.home()
    t.dot(10, "purple")
    t.penup()
    t.goto(10, -15)
    t.write("home() - returns to (0,0)", font=("Arial", 10, "normal"))
    
    t.hideturtle()
    
    print("Positioning demo complete!")
    screen.mainloop()


"""
==============================================================================
PRACTICE PROBLEMS
==============================================================================
"""

def practice_1_square():
    """
    EASY - Practice 1: Draw a square
    Draw a square with sides of 100 pixels.
    Don't use a loop yet - just use 4 forward() and 4 right() commands.
    """
    t, screen = setup_turtle()
    
    # YOUR CODE HERE
    # t.forward(100)
    # t.right(90)
    # ... continue for all 4 sides
    
    screen.mainloop()


def practice_2_triangle():
    """
    EASY - Practice 2: Draw an equilateral triangle
    All sides 100 pixels.
    Hint: What's the exterior angle of an equilateral triangle?
    """
    t, screen = setup_turtle()
    
    # YOUR CODE HERE
    
    screen.mainloop()


def practice_3_dashed_square():
    """
    MEDIUM - Practice 3: Dashed Square
    Draw a square where each side is a dashed line.
    Use the penup/pendown technique from the handout.
    """
    t, screen = setup_turtle()
    
    # YOUR CODE HERE
    
    screen.mainloop()


def practice_4_initials():
    """
    MEDIUM - Practice 4: Draw Your Initials
    Use turtle commands to draw your initials.
    Use penup() to move between letters without drawing.
    """
    t, screen = setup_turtle()
    
    # YOUR CODE HERE
    
    screen.mainloop()


def practice_5_colorful_path():
    """
    HARD - Practice 5: Rainbow Path
    Create a path that changes color every 20 pixels.
    Use at least 5 different colors.
    Make the path interesting (not just a straight line).
    """
    t, screen = setup_turtle()
    
    # YOUR CODE HERE
    
    screen.mainloop()


"""
==============================================================================
SOLUTIONS
==============================================================================
"""

def solution_1_square():
    """Solution for Practice 1: Square"""
    t, screen = setup_turtle()
    
    t.pensize(3)
    t.pencolor("blue")
    
    t.forward(100)
    t.right(90)
    t.forward(100)
    t.right(90)
    t.forward(100)
    t.right(90)
    t.forward(100)
    t.right(90)  # Return to original heading
    
    t.hideturtle()
    screen.mainloop()


def solution_2_triangle():
    """Solution for Practice 2: Triangle"""
    t, screen = setup_turtle()
    
    t.pensize(3)
    t.pencolor("green")
    
    # Exterior angle of equilateral triangle = 120°
    t.forward(100)
    t.right(120)
    t.forward(100)
    t.right(120)
    t.forward(100)
    t.right(120)
    
    t.hideturtle()
    screen.mainloop()


def solution_3_dashed_square():
    """Solution for Practice 3: Dashed Square"""
    t, screen = setup_turtle()
    
    t.pensize(3)
    t.pencolor("red")
    
    for side in range(4):  # 4 sides
        # Draw one dashed side
        for dash in range(5):
            t.pendown()
            t.forward(10)
            t.penup()
            t.forward(10)
        t.right(90)
    
    t.hideturtle()
    screen.mainloop()


def solution_4_initials():
    """Solution for Practice 4: Initials (example: 'AB')"""
    t, screen = setup_turtle()
    
    t.pensize(4)
    t.speed(5)
    
    # Draw 'A'
    t.penup()
    t.goto(-100, -50)
    t.pendown()
    t.pencolor("blue")
    
    t.left(75)
    t.forward(100)
    t.right(150)
    t.forward(100)
    t.backward(50)
    t.right(105)
    t.forward(30)
    
    # Move to 'B' position
    t.penup()
    t.goto(0, -50)
    t.setheading(90)  # Face up
    t.pendown()
    t.pencolor("red")
    
    # Draw 'B'
    t.forward(100)
    t.right(90)
    t.circle(-25, 180)
    t.circle(-25, 180)
    
    t.hideturtle()
    screen.mainloop()


def solution_5_colorful_path():
    """Solution for Practice 5: Rainbow Path"""
    t, screen = setup_turtle()
    
    t.pensize(5)
    t.speed(8)
    
    colors = ["red", "orange", "yellow", "green", "blue", "purple"]
    
    t.penup()
    t.goto(-200, 0)
    t.pendown()
    
    angle = 0
    for i in range(30):
        t.pencolor(colors[i % len(colors)])
        t.forward(20)
        angle += 10
        t.right(20)  # Spiral effect
    
    t.hideturtle()
    screen.mainloop()


"""
==============================================================================
MINI-PROJECT: TURTLE NAME TAG
==============================================================================

Create a program that:
1. Draws a decorative border (rectangle with rounded corners or pattern)
2. Writes "HELLO" at the top
3. Draws a line underneath
4. Writes "My name is" 
5. Writes your name in large letters
6. Uses at least 3 colors
"""

def mini_project_name_tag():
    """Mini-project: Create a name tag with turtle."""
    t, screen = setup_turtle()
    screen.bgcolor("lightyellow")
    
    t.speed(10)
    
    # Draw border
    t.penup()
    t.goto(-150, 100)
    t.pendown()
    t.pensize(5)
    t.pencolor("navy")
    
    for _ in range(2):
        t.forward(300)
        t.right(90)
        t.forward(200)
        t.right(90)
    
    # Draw decorative corners
    t.pencolor("gold")
    t.pensize(3)
    corners = [(-150, 100), (150, 100), (150, -100), (-150, -100)]
    for x, y in corners:
        t.penup()
        t.goto(x, y)
        t.pendown()
        t.dot(20, "gold")
    
    # Write "HELLO"
    t.penup()
    t.goto(-65, 40)
    t.pencolor("red")
    t.write("HELLO", font=("Arial", 30, "bold"))
    
    # Draw line
    t.goto(-100, 30)
    t.pendown()
    t.pencolor("navy")
    t.pensize(2)
    t.forward(200)
    
    # Write "My name is"
    t.penup()
    t.goto(-70, -10)
    t.pencolor("gray")
    t.write("My name is", font=("Arial", 14, "italic"))
    
    # Write name
    t.goto(-60, -60)
    t.pencolor("darkblue")
    t.write("Python", font=("Comic Sans MS", 28, "bold"))
    
    t.hideturtle()
    
    print("Name tag complete!")
    screen.mainloop()


"""
==============================================================================
CHAPTER SUMMARY
==============================================================================

Commands Learned:
- Movement: forward(), backward(), right(), left() (or fd, bk, rt, lt)
- Pen: penup(), pendown(), pencolor(), pensize() (or pu, pd)
- Position: goto(), setx(), sety(), home()

Key Concepts:
1. Turtle starts at (0,0) facing right
2. pendown = draws, penup = moves without drawing
3. Angles: right() is clockwise, left() is counter-clockwise
4. Coordinate system: positive x is right, positive y is up

Handout Answers:
- E) Explained penup/pendown/forward/back/right/left
- F) Dashed line: pendown-forward-penup-forward creates dash-gap pattern

==============================================================================
"""

if __name__ == "__main__":
    print("=" * 70)
    print("TURTLE LAB 01: BASICS")
    print("=" * 70)
    print()
    print("Available demos (call these functions):")
    print("  example_basic_movement()   - Shows forward, backward, turns")
    print("  example_pen_control()      - Shows penup/down, colors, sizes")
    print("  example_dashed_line()      - Handout Answer F")
    print("  example_positioning()      - Shows goto, setx, sety, home")
    print()
    print("Solutions:")
    print("  solution_1_square()")
    print("  solution_2_triangle()")
    print("  solution_3_dashed_square()")
    print("  solution_4_initials()")
    print("  solution_5_colorful_path()")
    print("  mini_project_name_tag()")
    print()
    print("Running dashed line demo (Handout F)...")
    print()
    
    # Run the main handout demo
    example_dashed_line()
