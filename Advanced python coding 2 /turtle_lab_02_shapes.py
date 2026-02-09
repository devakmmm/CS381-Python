"""
Turtle Lab 02: Shapes and Angles

Learning Objectives
- Draw polygons using loops.
- Explain turning angles (exterior angle = 360 / sides).
- Draw circles and stars with turtle.

Handout Answers (Relevant)
G) Turtle programs: square, triangle, hexagon, circle, 5-point star.
- Square: 4 sides, turn 90 degrees.
- Triangle: 3 sides, turn 120 degrees (360/3).
- Hexagon: 6 sides, turn 60 degrees (360/6).
- Circle: turtle.circle(radius) draws a circle with given radius.
- 5-point star: turn 144 degrees each step to create a star.

Worked Examples
- Square (side 100)
- Triangle (side 100)
- Hexagon (side 100)
- Circle (radius 50)
- Star (side 100)

Common Mistakes + Debugging Tips
- Turning by the interior angle instead of the exterior angle.
- Forgetting to lift pen when moving between shapes.

Mini-Project: Shape Gallery
Specs
- Draw a square, triangle, hexagon, circle, and star in one scene.
Solution included below.
"""

import turtle


def draw_polygon(sides: int, length: int) -> None:
    angle = 360 / sides
    for _ in range(sides):
        turtle.forward(length)
        turtle.right(angle)


def draw_square(length: int) -> None:
    draw_polygon(4, length)


def draw_triangle(length: int) -> None:
    draw_polygon(3, length)


def draw_hexagon(length: int) -> None:
    draw_polygon(6, length)


def draw_circle(radius: int) -> None:
    turtle.circle(radius)


def draw_star(length: int) -> None:
    for _ in range(5):
        turtle.forward(length)
        turtle.right(144)


def mini_project_shape_gallery() -> None:
    turtle.speed(0)

    draw_square(100)
    turtle.penup()
    turtle.forward(150)
    turtle.pendown()

    draw_triangle(100)
    turtle.penup()
    turtle.forward(150)
    turtle.pendown()

    draw_hexagon(100)
    turtle.penup()
    turtle.forward(150)
    turtle.pendown()

    draw_circle(50)
    turtle.penup()
    turtle.forward(150)
    turtle.pendown()

    draw_star(100)

    turtle.done()


# Practice Problems (Easy/Medium/Hard)
# 1) [Easy] Draw a square with side 50.
# 2) [Easy] Draw a triangle with side 80.
# 3) [Easy] Draw a hexagon with side 60.
# 4) [Medium] Draw an octagon using a loop.
# 5) [Medium] Draw a circle with radius 75.
# 6) [Medium] Draw two stars with different sizes.
# 7) [Hard] Draw a house (square + triangle roof).
# 8) [Hard] Draw a flower using multiple circles.
# 9) [Hard] Draw a spiral of squares.
# 10) [Hard] Create a function draw_polygon(sides, length) and test it.


# Solutions

def solution_p1() -> None:
    draw_square(50)


def solution_p2() -> None:
    draw_triangle(80)


def solution_p3() -> None:
    draw_hexagon(60)


def solution_p4() -> None:
    draw_polygon(8, 50)


def solution_p5() -> None:
    draw_circle(75)


def solution_p6() -> None:
    draw_star(80)
    turtle.penup()
    turtle.forward(120)
    turtle.pendown()
    draw_star(40)


def solution_p7() -> None:
    draw_square(100)
    turtle.left(90)
    turtle.forward(100)
    turtle.right(90)
    draw_triangle(100)


def solution_p8() -> None:
    for _ in range(6):
        draw_circle(50)
        turtle.right(60)


def solution_p9() -> None:
    length = 20
    for _ in range(10):
        draw_square(length)
        turtle.penup()
        turtle.forward(10)
        turtle.pendown()
        length += 10


def solution_p10() -> None:
    draw_polygon(5, 70)


if __name__ == "__main__":
    mini_project_shape_gallery()
