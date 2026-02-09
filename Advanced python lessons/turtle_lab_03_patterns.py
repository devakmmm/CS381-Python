"""
==============================================================================
TURTLE LAB 03: PATTERNS AND SPIRALS
==============================================================================

LEARNING OBJECTIVES:
By the end of this lab, you will be able to:
1. Create spiral patterns using changing variables
2. Understand how loop variables affect drawings
3. Create complex geometric patterns
4. Combine loops and mathematical relationships
5. Design and implement creative visual patterns

==============================================================================
HANDOUT ANSWER COVERED:
==============================================================================
- H) Explain what this does and why:
     for i in range(100):
         forward(10 + 5*i)
         right(120)

==============================================================================
THEORY NOTES: DYNAMIC PATTERNS
==============================================================================

USING LOOP VARIABLES IN DRAWINGS

The key to creating interesting patterns is to use the loop variable (i)
to CHANGE something with each iteration:

    for i in range(n):
        forward(10 + 5*i)  # Distance GROWS with i
        right(angle)

This creates SPIRALS because:
- Each side is longer than the previous
- The turning angle stays the same
- The result is an expanding spiral shape

COMMON PATTERNS:

1. GROWING SPIRAL:
   forward(i * 5)     # Distance increases linearly
   
2. SHRINKING SPIRAL:
   forward(100 - i)   # Distance decreases
   
3. OSCILLATING:
   forward(abs(50 - i))  # Distance goes down then up
   
4. EXPONENTIAL:
   forward(2 ** i)    # Distance doubles each time (careful - grows fast!)

COLOR PATTERNS:
You can also change COLOR based on i:
    colors = ["red", "blue", "green"]
    pencolor(colors[i % 3])  # Cycles through colors

==============================================================================
HANDOUT ANSWER H: THE SPIRAL TRIANGLE EXPLAINED
==============================================================================

CODE:
    for i in range(100):
        forward(10 + 5*i)
        right(120)

ANALYSIS:

The turn angle is 120°, which is the turn angle for a TRIANGLE.
But the forward distance CHANGES each time:

┌───────────────────────────────────────────────────────────────────────────┐
│ Iteration │  i  │  10 + 5*i  │ What happens                              │
├───────────┼─────┼────────────┼───────────────────────────────────────────│
│     0     │  0  │    10      │ Short side (10 px), turn 120°             │
│     1     │  1  │    15      │ Slightly longer (15 px), turn 120°        │
│     2     │  2  │    20      │ Longer (20 px), turn 120°                 │
│     3     │  3  │    25      │ Even longer (25 px), turn 120°            │
│    ...    │ ... │    ...     │ Keeps growing by 5 each time              │
│    99     │ 99  │   505      │ Very long (505 px), turn 120°             │
└───────────────────────────────────────────────────────────────────────────┘

RESULT: A triangular spiral that expands outward!

Each "layer" of the triangle is bigger than the previous one because
each of the three sides is 5 pixels longer than the corresponding side
in the previous layer.

WHY 120°?
- Creates a triangular pattern (360°/3 = 120°)
- If it were 90°, it would make a square spiral
- If it were 60°, it would make a hexagonal spiral

==============================================================================
CODE EXAMPLES
==============================================================================
"""

import turtle


def setup_turtle(title="Turtle Patterns"):
    """Set up turtle with common settings."""
    t = turtle.Turtle()
    screen = turtle.Screen()
    screen.title(title)
    t.speed(0)  # Fastest
    t.pensize(2)
    return t, screen


# ===========================================================================
# HANDOUT ANSWER H: Triangular Spiral
# ===========================================================================

def draw_triangular_spiral():
    """
    HANDOUT ANSWER H:
    Explains and demonstrates the triangular spiral code.
    
    for i in range(100):
        forward(10 + 5*i)
        right(120)
    """
    t, screen = setup_turtle("Handout H: Triangular Spiral")
    
    # Title
    t.penup()
    t.goto(-350, 260)
    t.pencolor("black")
    t.write("HANDOUT H: for i in range(100): forward(10 + 5*i); right(120)", 
            font=("Courier", 12, "bold"))
    
    # Explanation
    t.goto(-350, 230)
    t.write("Turn angle 120° = triangle shape", font=("Arial", 11, "normal"))
    t.goto(-350, 210)
    t.write("Distance grows: 10, 15, 20, 25, ... (increases by 5)", 
            font=("Arial", 11, "normal"))
    t.goto(-350, 190)
    t.write("Result: Expanding triangular spiral", font=("Arial", 11, "normal"))
    
    # Position for drawing
    t.goto(-50, -50)
    t.pendown()
    t.pencolor("blue")
    
    # THE HANDOUT CODE:
    for i in range(100):
        t.forward(10 + 5*i)
        t.right(120)
    
    t.hideturtle()
    
    print("Triangular spiral demo complete!")
    print("This shows the result of Handout H code.")
    screen.mainloop()


# ===========================================================================
# Spiral Variations
# ===========================================================================

def draw_square_spiral():
    """
    Square spiral - same concept but with 90° turns.
    """
    t, screen = setup_turtle("Square Spiral")
    
    t.pencolor("purple")
    
    for i in range(100):
        t.forward(5 + 3*i)  # Growing distance
        t.right(90)         # Square turns
    
    t.hideturtle()
    screen.mainloop()


def draw_hexagonal_spiral():
    """
    Hexagonal spiral - with 60° turns.
    """
    t, screen = setup_turtle("Hexagonal Spiral")
    
    t.pencolor("teal")
    
    for i in range(150):
        t.forward(3 + 2*i)  # Growing distance
        t.right(60)         # Hexagon turns
    
    t.hideturtle()
    screen.mainloop()


def draw_rainbow_spiral():
    """
    A colorful spiral that changes color with each iteration.
    """
    t, screen = setup_turtle("Rainbow Spiral")
    screen.bgcolor("black")
    
    colors = ["red", "orange", "yellow", "green", "cyan", "blue", "purple"]
    
    for i in range(200):
        t.pencolor(colors[i % len(colors)])
        t.forward(i * 2)
        t.right(91)  # Slightly more than 90 creates interesting pattern
    
    t.hideturtle()
    screen.mainloop()


# ===========================================================================
# Geometric Patterns
# ===========================================================================

def draw_circular_pattern():
    """
    Draw multiple squares rotated around a center point.
    Creates a flower-like pattern.
    """
    t, screen = setup_turtle("Circular Square Pattern")
    
    t.pencolor("red")
    
    for rotation in range(36):  # 36 squares, 10° apart
        # Draw a square
        for side in range(4):
            t.forward(100)
            t.right(90)
        
        # Rotate slightly for next square
        t.right(10)
    
    t.hideturtle()
    screen.mainloop()


def draw_star_burst():
    """
    Draw lines radiating from center like a starburst.
    """
    t, screen = setup_turtle("Starburst Pattern")
    screen.bgcolor("navy")
    
    t.pencolor("yellow")
    t.pensize(1)
    
    for i in range(72):  # 72 lines, 5° apart
        t.forward(200)
        t.backward(200)
        t.right(5)
    
    t.hideturtle()
    screen.mainloop()


def draw_nested_squares():
    """
    Draw multiple squares inside each other.
    """
    t, screen = setup_turtle("Nested Squares")
    
    colors = ["red", "orange", "yellow", "green", "blue", "purple"]
    
    # Start position
    x, y = -150, 150
    size = 300
    
    for i in range(6):
        t.pencolor(colors[i])
        t.penup()
        t.goto(x, y)
        t.pendown()
        
        # Draw square
        for side in range(4):
            t.forward(size)
            t.right(90)
        
        # Adjust for next square (smaller and offset)
        x += 25
        y -= 25
        size -= 50
    
    t.hideturtle()
    screen.mainloop()


def draw_web_pattern():
    """
    Draw a spider web-like pattern.
    """
    t, screen = setup_turtle("Web Pattern")
    screen.bgcolor("black")
    
    t.pencolor("white")
    t.pensize(1)
    
    # Draw radial lines first
    for i in range(12):
        t.forward(250)
        t.backward(250)
        t.right(30)
    
    # Draw concentric hexagons
    for radius in range(30, 251, 30):
        t.penup()
        t.goto(0, -radius)
        t.setheading(0)
        t.pendown()
        
        for j in range(6):
            t.forward(radius)
            t.right(60)
    
    t.hideturtle()
    screen.mainloop()


def draw_polygon_spiral():
    """
    Draw a spiral where the polygon shape changes.
    """
    t, screen = setup_turtle("Morphing Polygon Spiral")
    
    colors = ["red", "orange", "yellow", "green", "blue", "purple"]
    
    sides = 3  # Start with triangle
    
    for layer in range(18):  # 18 layers
        t.pencolor(colors[layer % len(colors)])
        
        # Draw one polygon
        angle = 360 / sides
        side_length = 20 + layer * 10
        
        for s in range(sides):
            t.forward(side_length)
            t.right(angle)
        
        # Move and change polygon
        t.right(20)  # Rotate for next polygon
        sides += 1
        if sides > 8:
            sides = 3
    
    t.hideturtle()
    screen.mainloop()


# ===========================================================================
# Mathematical Art
# ===========================================================================

def draw_spirograph():
    """
    Create a spirograph-like pattern.
    """
    t, screen = setup_turtle("Spirograph")
    screen.bgcolor("black")
    
    t.pensize(1)
    
    colors = ["red", "yellow", "blue", "green", "purple", "orange"]
    
    for i in range(360):
        t.pencolor(colors[i % 6])
        t.forward(i * 0.5)
        t.right(59)  # Not a perfect divisor of 360 creates complexity
    
    t.hideturtle()
    screen.mainloop()


def draw_fibonacci_spiral():
    """
    Draw a spiral based on Fibonacci sequence.
    """
    t, screen = setup_turtle("Fibonacci Spiral")
    
    t.pencolor("green")
    t.pensize(2)
    
    # Fibonacci numbers
    fib = [1, 1]
    for i in range(10):
        fib.append(fib[-1] + fib[-2])
    
    # Draw squares and arcs
    for i, size in enumerate(fib[:10]):
        size *= 10  # Scale up
        
        # Draw square
        t.pencolor("lightgray")
        for _ in range(4):
            t.forward(size)
            t.right(90)
        
        # Draw arc
        t.pencolor("green")
        t.circle(size, 90)
    
    t.hideturtle()
    screen.mainloop()


"""
==============================================================================
PRACTICE PROBLEMS
==============================================================================
"""

def practice_1_pentagon_spiral():
    """
    EASY - Practice 1: Pentagon Spiral
    Create a spiral using 72° turns (pentagon).
    Make each side grow by 3 pixels.
    """
    t, screen = setup_turtle()
    # YOUR CODE HERE
    # for i in range(80):
    #     ...
    screen.mainloop()


def practice_2_shrinking_spiral():
    """
    MEDIUM - Practice 2: Shrinking Spiral
    Create a spiral that starts large and gets smaller.
    Hint: Start with a large distance and subtract.
    """
    t, screen = setup_turtle()
    # YOUR CODE HERE
    screen.mainloop()


def practice_3_dual_spiral():
    """
    MEDIUM - Practice 3: Dual Spiral
    Create two spirals - one going clockwise, one counter-clockwise.
    Use different colors for each.
    """
    t, screen = setup_turtle()
    # YOUR CODE HERE
    screen.mainloop()


def practice_4_star_spiral():
    """
    HARD - Practice 4: Star Spiral
    Create a spiral of 5-pointed stars.
    Each star should be larger than the previous.
    """
    t, screen = setup_turtle()
    # YOUR CODE HERE
    screen.mainloop()


def practice_5_fractal_tree():
    """
    HARD - Practice 5: Simple Fractal Tree
    Draw a recursive tree pattern.
    Hint: Use recursion with decreasing branch length.
    """
    t, screen = setup_turtle()
    # YOUR CODE HERE
    screen.mainloop()


"""
==============================================================================
SOLUTIONS
==============================================================================
"""

def solution_1_pentagon_spiral():
    """Solution: Pentagon Spiral"""
    t, screen = setup_turtle("Pentagon Spiral")
    
    t.pencolor("teal")
    
    for i in range(80):
        t.forward(5 + 3*i)
        t.right(72)  # 360/5 = 72 for pentagon
    
    t.hideturtle()
    screen.mainloop()


def solution_2_shrinking_spiral():
    """Solution: Shrinking Spiral"""
    t, screen = setup_turtle("Shrinking Spiral")
    
    t.penup()
    t.goto(-150, 150)
    t.pendown()
    t.pencolor("purple")
    
    for i in range(50):
        distance = 300 - i*6
        if distance > 0:
            t.forward(distance)
            t.right(91)
    
    t.hideturtle()
    screen.mainloop()


def solution_3_dual_spiral():
    """Solution: Dual Spiral"""
    t, screen = setup_turtle("Dual Spiral")
    
    # First spiral - clockwise
    t.pencolor("blue")
    for i in range(100):
        t.forward(5 + 2*i)
        t.right(91)
    
    # Reset position
    t.penup()
    t.home()
    t.pendown()
    
    # Second spiral - counter-clockwise
    t.pencolor("red")
    for i in range(100):
        t.forward(5 + 2*i)
        t.left(91)
    
    t.hideturtle()
    screen.mainloop()


def solution_4_star_spiral():
    """Solution: Star Spiral"""
    t, screen = setup_turtle("Star Spiral")
    
    colors = ["red", "orange", "yellow", "green", "blue", "purple"]
    
    for layer in range(8):
        t.pencolor(colors[layer % len(colors)])
        
        # Draw a star
        star_size = 30 + layer * 20
        for point in range(5):
            t.forward(star_size)
            t.right(144)
        
        # Move and rotate for next star
        t.penup()
        t.forward(star_size / 2)
        t.right(20)
        t.pendown()
    
    t.hideturtle()
    screen.mainloop()


def solution_5_fractal_tree():
    """Solution: Simple Fractal Tree"""
    t, screen = setup_turtle("Fractal Tree")
    
    def draw_branch(length, depth):
        if depth == 0 or length < 5:
            return
        
        # Set color based on depth
        if depth > 4:
            t.pencolor("brown")
            t.pensize(depth)
        else:
            t.pencolor("green")
            t.pensize(1)
        
        t.forward(length)
        
        # Right branch
        t.right(30)
        draw_branch(length * 0.7, depth - 1)
        
        # Left branch
        t.left(60)
        draw_branch(length * 0.7, depth - 1)
        
        # Return to original position
        t.right(30)
        t.backward(length)
    
    # Position tree at bottom
    t.penup()
    t.goto(0, -200)
    t.setheading(90)  # Face up
    t.pendown()
    
    draw_branch(100, 7)
    
    t.hideturtle()
    screen.mainloop()


"""
==============================================================================
MINI-PROJECT: CREATE YOUR OWN PATTERN
==============================================================================

Design and implement a unique pattern that combines at least three techniques:
1. Changing size (using loop variable)
2. Changing color
3. Changing angle OR position

Be creative! Some ideas:
- Galaxy spiral with stars
- Mandala pattern
- Abstract art
- Optical illusion
"""

def mini_project_galaxy():
    """Mini-project: A galaxy-like pattern with spiral and stars."""
    t, screen = setup_turtle("Galaxy Pattern")
    screen.bgcolor("black")
    
    # Draw spiral arms
    t.pensize(2)
    
    for arm in range(3):  # 3 spiral arms
        t.penup()
        t.home()
        t.right(arm * 120)  # Space arms 120° apart
        t.pendown()
        
        for i in range(60):
            # Color gradient from center to edge
            intensity = min(255, 100 + i * 2)
            t.pencolor(intensity/255, intensity/255, 1)  # Blue-ish
            
            t.forward(3 + i * 1.5)
            t.right(30 + i * 0.5)  # Curve outward
    
    # Draw scattered stars
    import random
    t.penup()
    
    for _ in range(100):
        x = random.randint(-350, 350)
        y = random.randint(-250, 250)
        size = random.randint(1, 4)
        
        t.goto(x, y)
        brightness = random.random()
        t.dot(size, (brightness, brightness, brightness))
    
    # Draw center glow
    t.goto(0, 0)
    for size in range(50, 0, -5):
        intensity = size / 50
        t.dot(size, (1, 1, intensity))
    
    t.hideturtle()
    screen.mainloop()


def mini_project_mandala():
    """Mini-project: A colorful mandala pattern."""
    t, screen = setup_turtle("Mandala")
    screen.bgcolor("ivory")
    
    t.pensize(1)
    
    colors = ["#FF6B6B", "#4ECDC4", "#45B7D1", "#96CEB4", "#FFEAA7", "#DDA0DD"]
    
    # Draw concentric layers
    for layer in range(6):
        t.pencolor(colors[layer])
        
        # Number of petals increases with each layer
        petals = 12 + layer * 6
        angle = 360 / petals
        radius = 30 + layer * 30
        
        for p in range(petals):
            t.penup()
            t.home()
            t.setheading(p * angle)
            t.forward(radius)
            t.pendown()
            
            # Draw a petal
            if layer % 2 == 0:
                # Circle petal
                t.circle(15 + layer * 3, 180)
            else:
                # Diamond petal
                for _ in range(2):
                    t.forward(20 + layer * 3)
                    t.right(60)
                    t.forward(20 + layer * 3)
                    t.right(120)
    
    # Draw center
    t.penup()
    t.home()
    t.dot(30, "#FF6B6B")
    t.dot(20, "#FFEAA7")
    t.dot(10, "#4ECDC4")
    
    t.hideturtle()
    screen.mainloop()


"""
==============================================================================
CHAPTER SUMMARY
==============================================================================

Key Concepts:
1. Loop variable (i) can control ANY aspect of the drawing:
   - Distance: forward(10 + 5*i)
   - Color: pencolor(colors[i % len(colors)])
   - Angle: right(angle + i)

2. The turn angle determines the base shape:
   - 90° = square-based spiral
   - 120° = triangle-based spiral
   - 60° = hexagon-based spiral

3. Handout H Explained:
   - forward(10 + 5*i) creates growing sides
   - right(120) creates triangular pattern
   - Result: expanding triangular spiral

Pattern Creation Tips:
- Small changes in angle (e.g., 91° vs 90°) create interesting effects
- Combining multiple patterns creates complexity
- Color cycling adds visual interest

==============================================================================
"""

if __name__ == "__main__":
    print("=" * 70)
    print("TURTLE LAB 03: PATTERNS AND SPIRALS")
    print("=" * 70)
    print()
    print("HANDOUT H Solution:")
    print("  draw_triangular_spiral()  - The handout spiral explained")
    print()
    print("Pattern Demos:")
    print("  draw_square_spiral()")
    print("  draw_hexagonal_spiral()")
    print("  draw_rainbow_spiral()")
    print("  draw_circular_pattern()")
    print("  draw_star_burst()")
    print("  draw_nested_squares()")
    print("  draw_web_pattern()")
    print("  draw_spirograph()")
    print()
    print("Mini-Projects:")
    print("  mini_project_galaxy()")
    print("  mini_project_mandala()")
    print()
    print("Running Handout H demo...")
    
    draw_triangular_spiral()
