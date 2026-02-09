"""
==============================================================================
TURTLE LAB 02: SHAPES - POLYGONS AND STARS
==============================================================================

LEARNING OBJECTIVES:
By the end of this lab, you will be able to:
1. Calculate turning angles for any regular polygon
2. Draw squares, triangles, hexagons using loops
3. Draw circles and arcs
4. Draw stars with the correct angles
5. Understand the mathematical relationship between sides and angles

==============================================================================
HANDOUT ANSWERS COVERED:
==============================================================================
- G) Write turtle programs: square (side 100), triangle (side 100), 
     hexagon (side 100), circle, 5-point star. Explain turning angles.

==============================================================================
THEORY NOTES: TURNING ANGLES FOR POLYGONS
==============================================================================

THE KEY INSIGHT: EXTERIOR ANGLES

When drawing a closed polygon, the turtle must turn a total of 360°
to end up facing the same direction it started.

For a REGULAR polygon (all sides and angles equal):
    Turn angle = 360° / number_of_sides

┌─────────────────────────────────────────────────────────────────────────────┐
│ SHAPE          │ SIDES │ TURN ANGLE           │ FORMULA                     │
├────────────────┼───────┼──────────────────────┼─────────────────────────────│
│ Equilateral    │   3   │ 360° / 3 = 120°      │ Turn right(120) at corners  │
│ Triangle       │       │                      │                             │
├────────────────┼───────┼──────────────────────┼─────────────────────────────│
│ Square         │   4   │ 360° / 4 = 90°       │ Turn right(90) at corners   │
├────────────────┼───────┼──────────────────────┼─────────────────────────────│
│ Pentagon       │   5   │ 360° / 5 = 72°       │ Turn right(72) at corners   │
├────────────────┼───────┼──────────────────────┼─────────────────────────────│
│ Hexagon        │   6   │ 360° / 6 = 60°       │ Turn right(60) at corners   │
├────────────────┼───────┼──────────────────────┼─────────────────────────────│
│ Octagon        │   8   │ 360° / 8 = 45°       │ Turn right(45) at corners   │
└─────────────────────────────────────────────────────────────────────────────┘

WHY 360°?

When you walk around any closed shape and return to your starting point
facing the same direction, you've made exactly ONE complete rotation (360°).

Example - Walking around a square:
    Start facing East →
    Walk side 1, turn right 90° (now facing South)
    Walk side 2, turn right 90° (now facing West)
    Walk side 3, turn right 90° (now facing North)
    Walk side 4, turn right 90° (now facing East again!)
    
    Total turn: 90° × 4 = 360° ✓

==============================================================================
THEORY NOTES: DRAWING CIRCLES
==============================================================================

Turtle's circle() function:
    
    circle(radius)           # Full circle, counter-clockwise
    circle(radius, extent)   # Arc with specified degrees
    circle(radius, extent, steps)  # Polygon approximation

Key behaviors:
- Positive radius: circle drawn to LEFT of turtle
- Negative radius: circle drawn to RIGHT of turtle
- Circle starts at current position (not centered there)

To CENTER a circle at a position:
    1. Move down by the radius
    2. Draw circle
    3. Move back up

==============================================================================
THEORY NOTES: DRAWING STARS
==============================================================================

5-POINT STAR:
The turn angle for a 5-pointed star is NOT 72° (that's for a pentagon).

For a star, we're not making exterior angles - we're making the
"points" by turning MORE than 180°.

Turn angle = 180° - (interior angle of point)
           = 180° - 36° = 144°

Or think of it this way:
- A 5-pointed star turns through 720° total (2 complete rotations)
- Turn angle = 720° / 5 = 144°

Verification: Draw a 5-pointed star and count - you end up facing
the same way but have gone around the center TWICE.

==============================================================================
HANDOUT ANSWER G: ALL SHAPE PROGRAMS
==============================================================================
"""

import turtle


def setup_turtle(title="Turtle Shapes"):
    """Set up turtle with common settings."""
    t = turtle.Turtle()
    screen = turtle.Screen()
    screen.title(title)
    t.speed(5)
    t.pensize(3)
    return t, screen


# ===========================================================================
# HANDOUT G - Part 1: SQUARE (side 100) using a loop
# ===========================================================================

def draw_square():
    """
    HANDOUT ANSWER G: Square with side 100 using a loop.
    
    Turn angle = 360° / 4 = 90°
    
    We repeat 4 times:
        - Move forward 100 pixels
        - Turn right 90°
    """
    t, screen = setup_turtle("Square (side 100)")
    
    # Explanation
    t.penup()
    t.goto(-300, 200)
    t.write("SQUARE: Turn angle = 360° / 4 = 90°", font=("Arial", 14, "bold"))
    
    # Position for drawing
    t.goto(-50, 50)
    t.pendown()
    t.pencolor("blue")
    
    # THE LOOP CODE:
    for i in range(4):  # 4 sides
        t.forward(100)  # Each side is 100 pixels
        t.right(90)     # Turn 90° at each corner
    
    # Label
    t.penup()
    t.goto(-50, -80)
    t.pencolor("black")
    t.write("for i in range(4):\n    forward(100)\n    right(90)", 
            font=("Courier", 10, "normal"))
    
    t.hideturtle()
    screen.mainloop()


# ===========================================================================
# HANDOUT G - Part 2: EQUILATERAL TRIANGLE (side 100)
# ===========================================================================

def draw_triangle():
    """
    HANDOUT ANSWER G: Equilateral triangle with side 100.
    
    Turn angle = 360° / 3 = 120°
    
    We repeat 3 times:
        - Move forward 100 pixels
        - Turn right 120°
    """
    t, screen = setup_turtle("Triangle (side 100)")
    
    # Explanation
    t.penup()
    t.goto(-300, 200)
    t.write("TRIANGLE: Turn angle = 360° / 3 = 120°", font=("Arial", 14, "bold"))
    
    # Position for drawing
    t.goto(-50, -30)
    t.pendown()
    t.pencolor("green")
    
    # THE LOOP CODE:
    for i in range(3):  # 3 sides
        t.forward(100)  # Each side is 100 pixels
        t.right(120)    # Turn 120° at each corner
    
    # Label
    t.penup()
    t.goto(-50, -80)
    t.pencolor("black")
    t.write("for i in range(3):\n    forward(100)\n    right(120)", 
            font=("Courier", 10, "normal"))
    
    t.hideturtle()
    screen.mainloop()


# ===========================================================================
# HANDOUT G - Part 3: HEXAGON (side 100)
# ===========================================================================

def draw_hexagon():
    """
    HANDOUT ANSWER G: Regular hexagon with side 100.
    
    Turn angle = 360° / 6 = 60°
    
    We repeat 6 times:
        - Move forward 100 pixels
        - Turn right 60°
    """
    t, screen = setup_turtle("Hexagon (side 100)")
    
    # Explanation
    t.penup()
    t.goto(-300, 200)
    t.write("HEXAGON: Turn angle = 360° / 6 = 60°", font=("Arial", 14, "bold"))
    
    # Position for drawing
    t.goto(-50, 30)
    t.pendown()
    t.pencolor("purple")
    
    # THE LOOP CODE:
    for i in range(6):  # 6 sides
        t.forward(100)  # Each side is 100 pixels
        t.right(60)     # Turn 60° at each corner
    
    # Label
    t.penup()
    t.goto(-50, -130)
    t.pencolor("black")
    t.write("for i in range(6):\n    forward(100)\n    right(60)", 
            font=("Courier", 10, "normal"))
    
    t.hideturtle()
    screen.mainloop()


# ===========================================================================
# HANDOUT G - Part 4: CIRCLE
# ===========================================================================

def draw_circle():
    """
    HANDOUT ANSWER G: Draw a circle.
    
    Method 1: Using turtle's circle() function
    Method 2: Approximation with many small sides
    """
    t, screen = setup_turtle("Circle")
    
    # Explanation
    t.penup()
    t.goto(-300, 230)
    t.write("CIRCLE: Two methods shown", font=("Arial", 14, "bold"))
    
    # Method 1: Built-in circle()
    t.penup()
    t.goto(-200, -50)
    t.pendown()
    t.pencolor("red")
    t.circle(80)  # radius 80
    
    t.penup()
    t.goto(-200, -100)
    t.pencolor("black")
    t.write("circle(80)", font=("Courier", 10, "normal"))
    
    # Method 2: Many-sided polygon approximation
    t.penup()
    t.goto(100, -50)
    t.pendown()
    t.pencolor("blue")
    
    # A circle is just a polygon with MANY sides
    # 36 sides, each with a small turn
    sides = 36
    side_length = 2 * 3.14159 * 80 / sides  # Circumference / sides
    turn_angle = 360 / sides
    
    for i in range(sides):
        t.forward(side_length)
        t.right(turn_angle)
    
    t.penup()
    t.goto(50, -100)
    t.pencolor("black")
    t.write("36-sided polygon\n(circle approximation)", font=("Courier", 10, "normal"))
    
    t.hideturtle()
    screen.mainloop()


# ===========================================================================
# HANDOUT G - Part 5: 5-POINT STAR
# ===========================================================================

def draw_star():
    """
    HANDOUT ANSWER G: Draw a 5-pointed star.
    
    Turn angle = 144° (= 720° / 5, since we go around twice)
    
    Why 144°?
    - At each point of the star, we turn very sharply
    - The total rotation for a 5-pointed star is 720° (2 full turns)
    - 720° / 5 points = 144° per turn
    
    Alternatively: 180° - 36° = 144°
    (where 36° is the interior angle of each star point)
    """
    t, screen = setup_turtle("5-Point Star")
    
    # Explanation
    t.penup()
    t.goto(-350, 230)
    t.write("5-POINT STAR: Turn angle = 144°", font=("Arial", 14, "bold"))
    t.goto(-350, 200)
    t.write("(720° total rotation / 5 points = 144°)", font=("Arial", 10, "italic"))
    
    # Position for drawing
    t.goto(-50, 50)
    t.pendown()
    t.pencolor("gold")
    t.fillcolor("yellow")
    
    # Fill the star with color
    t.begin_fill()
    
    # THE LOOP CODE:
    for i in range(5):  # 5 points
        t.forward(150)  # Length of each line
        t.right(144)    # Turn 144° to create star point
    
    t.end_fill()
    
    # Label
    t.penup()
    t.goto(-100, -130)
    t.pencolor("black")
    t.write("for i in range(5):\n    forward(150)\n    right(144)", 
            font=("Courier", 10, "normal"))
    
    # Show angle explanation
    t.goto(100, 50)
    t.write("Each external turn: 144°", font=("Arial", 10, "normal"))
    t.goto(100, 30)
    t.write("Total: 144° × 5 = 720°", font=("Arial", 10, "normal"))
    t.goto(100, 10)
    t.write("= 2 full rotations", font=("Arial", 10, "normal"))
    
    t.hideturtle()
    screen.mainloop()


# ===========================================================================
# UTILITY: Draw any regular polygon
# ===========================================================================

def draw_polygon(sides, side_length=100):
    """
    Draw any regular polygon with specified number of sides.
    
    Args:
        sides: Number of sides (3=triangle, 4=square, etc.)
        side_length: Length of each side in pixels
    """
    t, screen = setup_turtle(f"Regular Polygon ({sides} sides)")
    
    turn_angle = 360 / sides
    
    # Explanation
    t.penup()
    t.goto(-300, 200)
    t.write(f"{sides}-sided polygon: Turn angle = 360°/{sides} = {turn_angle}°", 
            font=("Arial", 14, "bold"))
    
    # Position for drawing
    t.goto(-side_length/2, side_length/2)
    t.pendown()
    t.pencolor("teal")
    
    for i in range(sides):
        t.forward(side_length)
        t.right(turn_angle)
    
    t.hideturtle()
    screen.mainloop()


# ===========================================================================
# ALL SHAPES COMBINED
# ===========================================================================

def draw_all_shapes():
    """
    Draws all handout shapes on one screen for comparison.
    """
    t, screen = setup_turtle("All Shapes - Handout G")
    
    t.speed(8)
    
    # Title
    t.penup()
    t.goto(-350, 250)
    t.write("HANDOUT G: All Shapes with Turn Angles", font=("Arial", 16, "bold"))
    
    # Draw square
    t.goto(-300, 150)
    t.pendown()
    t.pencolor("blue")
    for i in range(4):
        t.forward(60)
        t.right(90)
    t.penup()
    t.goto(-300, 70)
    t.pencolor("black")
    t.write("Square\n90°", font=("Arial", 10, "normal"))
    
    # Draw triangle
    t.goto(-150, 100)
    t.pendown()
    t.pencolor("green")
    for i in range(3):
        t.forward(70)
        t.right(120)
    t.penup()
    t.goto(-150, 70)
    t.pencolor("black")
    t.write("Triangle\n120°", font=("Arial", 10, "normal"))
    
    # Draw hexagon
    t.goto(30, 130)
    t.pendown()
    t.pencolor("purple")
    for i in range(6):
        t.forward(40)
        t.right(60)
    t.penup()
    t.goto(30, 70)
    t.pencolor("black")
    t.write("Hexagon\n60°", font=("Arial", 10, "normal"))
    
    # Draw circle
    t.goto(200, 80)
    t.pendown()
    t.pencolor("red")
    t.circle(40)
    t.penup()
    t.goto(180, 70)
    t.pencolor("black")
    t.write("Circle", font=("Arial", 10, "normal"))
    
    # Draw star
    t.goto(-100, -50)
    t.pendown()
    t.pencolor("gold")
    for i in range(5):
        t.forward(80)
        t.right(144)
    t.penup()
    t.goto(-100, -180)
    t.pencolor("black")
    t.write("Star\n144°", font=("Arial", 10, "normal"))
    
    # Formula reminder
    t.goto(100, -50)
    t.write("FORMULA:", font=("Arial", 12, "bold"))
    t.goto(100, -75)
    t.write("Turn angle = 360° / sides", font=("Arial", 11, "normal"))
    t.goto(100, -100)
    t.write("(for regular polygons)", font=("Arial", 9, "italic"))
    t.goto(100, -140)
    t.write("Star = 720° / points", font=("Arial", 11, "normal"))
    t.goto(100, -165)
    t.write("(goes around twice)", font=("Arial", 9, "italic"))
    
    t.hideturtle()
    screen.mainloop()


"""
==============================================================================
PRACTICE PROBLEMS
==============================================================================
"""

def practice_1_pentagon():
    """
    EASY - Practice 1: Draw a regular pentagon (5 sides)
    Calculate the turn angle and use a loop.
    """
    t, screen = setup_turtle()
    # YOUR CODE HERE
    screen.mainloop()


def practice_2_octagon():
    """
    EASY - Practice 2: Draw a regular octagon (8 sides)
    """
    t, screen = setup_turtle()
    # YOUR CODE HERE
    screen.mainloop()


def practice_3_six_point_star():
    """
    MEDIUM - Practice 3: Draw a 6-pointed star
    Hint: It's made of two overlapping triangles!
    """
    t, screen = setup_turtle()
    # YOUR CODE HERE
    screen.mainloop()


def practice_4_shape_in_shape():
    """
    MEDIUM - Practice 4: Draw a square inside a square
    The inner square should be rotated 45° and smaller.
    """
    t, screen = setup_turtle()
    # YOUR CODE HERE
    screen.mainloop()


def practice_5_spiral_square():
    """
    HARD - Practice 5: Draw a square spiral
    Each side should be slightly longer than the previous.
    """
    t, screen = setup_turtle()
    # YOUR CODE HERE
    screen.mainloop()


"""
==============================================================================
SOLUTIONS
==============================================================================
"""

def solution_1_pentagon():
    """Solution for Practice 1: Pentagon"""
    t, screen = setup_turtle("Pentagon")
    
    t.pensize(3)
    t.pencolor("teal")
    
    # 5 sides, turn angle = 360/5 = 72
    for i in range(5):
        t.forward(100)
        t.right(72)
    
    t.hideturtle()
    screen.mainloop()


def solution_2_octagon():
    """Solution for Practice 2: Octagon"""
    t, screen = setup_turtle("Octagon")
    
    t.pensize(3)
    t.pencolor("orange")
    
    # 8 sides, turn angle = 360/8 = 45
    for i in range(8):
        t.forward(75)
        t.right(45)
    
    t.hideturtle()
    screen.mainloop()


def solution_3_six_point_star():
    """Solution for Practice 3: 6-pointed star"""
    t, screen = setup_turtle("6-Point Star")
    
    t.speed(8)
    t.pensize(3)
    
    # Method: Two overlapping triangles
    t.penup()
    t.goto(-50, 50)
    t.pendown()
    
    # First triangle (pointing up)
    t.pencolor("blue")
    for i in range(3):
        t.forward(100)
        t.right(120)
    
    # Position for second triangle
    t.penup()
    t.goto(0, 85)  # Adjust to center it
    t.setheading(180)  # Point down
    t.pendown()
    
    # Second triangle (pointing down)
    t.pencolor("red")
    for i in range(3):
        t.forward(100)
        t.right(120)
    
    t.hideturtle()
    screen.mainloop()


def solution_4_shape_in_shape():
    """Solution for Practice 4: Square in square"""
    t, screen = setup_turtle("Square in Square")
    
    t.speed(6)
    t.pensize(3)
    
    # Outer square
    t.pencolor("blue")
    t.penup()
    t.goto(-75, 75)
    t.pendown()
    for i in range(4):
        t.forward(150)
        t.right(90)
    
    # Inner rotated square
    t.pencolor("red")
    t.penup()
    t.goto(0, 75)  # Start at midpoint of top edge
    t.right(45)    # Rotate 45 degrees
    t.pendown()
    
    # Inner square side length = outer / sqrt(2) ≈ 106
    inner_size = 150 / (2 ** 0.5)
    for i in range(4):
        t.forward(inner_size)
        t.right(90)
    
    t.hideturtle()
    screen.mainloop()


def solution_5_spiral_square():
    """Solution for Practice 5: Square spiral"""
    t, screen = setup_turtle("Square Spiral")
    
    t.speed(10)
    t.pensize(2)
    t.pencolor("purple")
    
    side_length = 10
    increment = 5
    
    for i in range(50):  # 50 sides
        t.forward(side_length)
        t.right(90)
        side_length += increment
    
    t.hideturtle()
    screen.mainloop()


"""
==============================================================================
MINI-PROJECT: SHAPE GALLERY
==============================================================================

Create a program that displays a gallery of shapes:
- Draw at least 6 different shapes arranged nicely
- Each shape should be a different color
- Label each shape with its name and turn angle
- Add a title at the top
"""

def mini_project_shape_gallery():
    """Mini-project: Create a gallery of labeled shapes."""
    t, screen = setup_turtle("Shape Gallery")
    screen.bgcolor("ivory")
    
    t.speed(10)
    t.pensize(3)
    
    # Title
    t.penup()
    t.goto(-150, 250)
    t.pencolor("navy")
    t.write("POLYGON GALLERY", font=("Arial", 24, "bold"))
    
    # Shape data: (position, sides, size, color, name)
    shapes = [
        ((-280, 150), 3, 60, "red", "Triangle (120°)"),
        ((-100, 150), 4, 50, "blue", "Square (90°)"),
        ((100, 150), 5, 40, "green", "Pentagon (72°)"),
        ((-280, 0), 6, 35, "purple", "Hexagon (60°)"),
        ((-100, 0), 8, 30, "orange", "Octagon (45°)"),
        ((100, 0), 10, 25, "teal", "Decagon (36°)"),
    ]
    
    for pos, sides, size, color, name in shapes:
        # Position
        t.penup()
        t.goto(pos)
        t.setheading(0)
        t.pendown()
        
        # Draw shape
        t.pencolor(color)
        turn_angle = 360 / sides
        for i in range(sides):
            t.forward(size)
            t.right(turn_angle)
        
        # Label
        t.penup()
        t.goto(pos[0], pos[1] - 40 - size)
        t.pencolor("black")
        t.write(name, font=("Arial", 9, "normal"))
    
    # Draw a star separately
    t.penup()
    t.goto(-50, -150)
    t.pendown()
    t.pencolor("gold")
    for i in range(5):
        t.forward(60)
        t.right(144)
    t.penup()
    t.goto(-80, -230)
    t.pencolor("black")
    t.write("5-Point Star (144°)", font=("Arial", 9, "normal"))
    
    t.hideturtle()
    screen.mainloop()


"""
==============================================================================
CHAPTER SUMMARY
==============================================================================

Key Formulas:
- Regular polygon turn angle = 360° / number_of_sides
- 5-pointed star turn angle = 144° (720° / 5)

Shapes Learned:
- Triangle: 3 sides, 120° turn
- Square: 4 sides, 90° turn
- Pentagon: 5 sides, 72° turn
- Hexagon: 6 sides, 60° turn
- Octagon: 8 sides, 45° turn
- Circle: Use circle() or many-sided polygon

Handout G Complete:
✓ Square using loop
✓ Triangle with turn angle explanation
✓ Hexagon with turn angle explanation
✓ Circle
✓ 5-point star with turn angle explanation

==============================================================================
"""

if __name__ == "__main__":
    print("=" * 70)
    print("TURTLE LAB 02: SHAPES")
    print("=" * 70)
    print()
    print("HANDOUT G Solutions:")
    print("  draw_square()     - Square with side 100")
    print("  draw_triangle()   - Equilateral triangle")
    print("  draw_hexagon()    - Regular hexagon")
    print("  draw_circle()     - Circle (two methods)")
    print("  draw_star()       - 5-point star")
    print("  draw_all_shapes() - All shapes on one screen")
    print()
    print("Utility:")
    print("  draw_polygon(sides, side_length) - Any regular polygon")
    print()
    print("Running combined demo...")
    
    draw_all_shapes()
