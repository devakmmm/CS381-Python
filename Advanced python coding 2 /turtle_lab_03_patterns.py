"""
Turtle Lab 03: Patterns and Spirals

Learning Objectives
- Use loops to create patterns.
- Explain how incremental changes affect drawings.
- Analyze and predict turtle loop behavior.

Handout Answers (Relevant)
H) Explain what this does and why:
for i in range(100):
    forward(10 + 5*i)
    right(120)

Explanation:
- Each iteration moves farther (10 + 5*i increases), then turns right 120 degrees.
- A 120-degree turn makes a triangle-like path; increasing side length creates a growing spiral of triangles.

Worked Example
- Draw a growing triangle spiral.

Common Mistakes + Debugging Tips
- Forgetting to reset the turtle position between patterns.
- Using very large loop counts, causing slow drawings.

Mini-Project: Spiral Showcase
Specs
- Draw three spirals: triangle spiral, square spiral, and circle spiral.
Solution included below.
"""

import turtle


def triangle_spiral(steps: int) -> None:
    for i in range(steps):
        turtle.forward(10 + 5 * i)
        turtle.right(120)


def square_spiral(steps: int) -> None:
    length = 5
    for _ in range(steps):
        turtle.forward(length)
        turtle.right(90)
        length += 5


def circle_spiral(steps: int) -> None:
    radius = 5
    for _ in range(steps):
        turtle.circle(radius)
        radius += 3


def mini_project_spiral_showcase() -> None:
    turtle.speed(0)

    triangle_spiral(40)
    turtle.penup()
    turtle.goto(-200, -100)
    turtle.pendown()

    square_spiral(40)
    turtle.penup()
    turtle.goto(200, -100)
    turtle.pendown()

    circle_spiral(20)

    turtle.done()


# Practice Problems (Easy/Medium/Hard)
# 1) [Easy] Draw a spiral of triangles with 20 steps.
# 2) [Easy] Draw a square spiral with 15 steps.
# 3) [Easy] Draw a circle spiral with 10 steps.
# 4) [Medium] Change the triangle spiral angle to 144 degrees and observe.
# 5) [Medium] Create a spiral of hexagons.
# 6) [Medium] Use a loop to draw 36 small lines in a circle.
# 7) [Hard] Create a spiral where color changes each step.
# 8) [Hard] Draw a pattern with nested squares.
# 9) [Hard] Combine penup/pendown to create a dotted spiral.
# 10) [Hard] Build a function spiral_polygon(sides, steps).


# Solutions

def solution_p1() -> None:
    triangle_spiral(20)


def solution_p2() -> None:
    square_spiral(15)


def solution_p3() -> None:
    circle_spiral(10)


def solution_p4() -> None:
    for i in range(30):
        turtle.forward(10 + 5 * i)
        turtle.right(144)


def solution_p5() -> None:
    length = 5
    for _ in range(30):
        for _ in range(6):
            turtle.forward(length)
            turtle.right(60)
        length += 4


def solution_p6() -> None:
    for _ in range(36):
        turtle.forward(50)
        turtle.back(50)
        turtle.right(10)


def solution_p7() -> None:
    colors = ["red", "blue", "green", "orange", "purple"]
    for i in range(30):
        turtle.pencolor(colors[i % len(colors)])
        turtle.forward(5 + 4 * i)
        turtle.right(90)


def solution_p8() -> None:
    length = 20
    for _ in range(10):
        for _ in range(4):
            turtle.forward(length)
            turtle.right(90)
        length += 10


def solution_p9() -> None:
    for i in range(30):
        turtle.pendown()
        turtle.forward(5 + i)
        turtle.penup()
        turtle.forward(5)
        turtle.right(90)


def solution_p10() -> None:
    def spiral_polygon(sides: int, steps: int) -> None:
        length = 5
        angle = 360 / sides
        for _ in range(steps):
            for _ in range(sides):
                turtle.forward(length)
                turtle.right(angle)
            length += 4

    spiral_polygon(5, 20)


if __name__ == "__main__":
    mini_project_spiral_showcase()
