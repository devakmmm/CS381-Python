"""
Turtle Lab 01: Basics and Pen Control

Learning Objectives
- Use turtle to draw with forward/back/left/right.
- Explain penup() and pendown() effects.
- Predict the drawing produced by a simple loop.

Handout Answers (Relevant)
E) Turtle commands:
- penup(): lifts the pen; movement does not draw.
- pendown(): lowers the pen; movement draws.
- forward(n): move forward n pixels.
- back(n): move backward n pixels.
- right(angle): turn clockwise by angle degrees.
- left(angle): turn counter-clockwise by angle degrees.

F) Predict what this does, then show:
for i in range(10):
    pendown()
    forward(15)
    penup()
    forward(15)

Explanation:
- Each loop iteration draws a 15-pixel line, then lifts the pen and moves another 15 pixels.
- The result is a dashed line of 10 segments with gaps of equal length.

Worked Example
- Draw a simple line and then a gap.

Common Mistakes + Debugging Tips
- Forgetting to call turtle.done() so the window stays open.
- Moving without pendown() and wondering why nothing draws.
- Mixing degrees and radians (turtle uses degrees).

Mini-Project: Dashed Line Art
Specs
- Draw three dashed lines in different directions.
Solution included below.
"""

import turtle


def draw_dashed_line(segments: int, length: int, gap: int) -> None:
    for _ in range(segments):
        turtle.pendown()
        turtle.forward(length)
        turtle.penup()
        turtle.forward(gap)


def mini_project_dashed_lines() -> None:
    turtle.speed(0)

    draw_dashed_line(10, 15, 15)
    turtle.right(90)
    draw_dashed_line(10, 15, 15)
    turtle.right(90)
    draw_dashed_line(10, 15, 15)

    turtle.done()


# Practice Problems (Easy/Medium/Hard)
# 1) [Easy] Move forward 100, then back 100.
# 2) [Easy] Lift pen, move forward 50, lower pen, draw 50.
# 3) [Easy] Draw a small line, lift pen, move, draw again.
# 4) [Medium] Draw a dashed line with 5 segments of length 20.
# 5) [Medium] Draw a dashed line at a 45 degree angle.
# 6) [Medium] Use a loop to draw 12 small dashes in a circle.
# 7) [Hard] Draw a rectangle using penup/pendown to create gaps.
# 8) [Hard] Draw a staircase pattern.
# 9) [Hard] Draw a dashed triangle.
# 10) [Hard] Create a function draw_dashes(segments, length, gap).


# Solutions

def solution_p1() -> None:
    turtle.forward(100)
    turtle.back(100)


def solution_p2() -> None:
    turtle.penup()
    turtle.forward(50)
    turtle.pendown()
    turtle.forward(50)


def solution_p3() -> None:
    turtle.forward(20)
    turtle.penup()
    turtle.forward(10)
    turtle.pendown()
    turtle.forward(20)


def solution_p4() -> None:
    draw_dashed_line(5, 20, 10)


def solution_p5() -> None:
    turtle.left(45)
    draw_dashed_line(5, 20, 10)


def solution_p6() -> None:
    for _ in range(12):
        draw_dashed_line(1, 10, 5)
        turtle.right(30)


def solution_p7() -> None:
    for _ in range(2):
        draw_dashed_line(4, 20, 10)
        turtle.right(90)
        draw_dashed_line(2, 20, 10)
        turtle.right(90)


def solution_p8() -> None:
    for _ in range(5):
        turtle.forward(20)
        turtle.right(90)
        turtle.forward(20)
        turtle.left(90)


def solution_p9() -> None:
    for _ in range(3):
        draw_dashed_line(5, 10, 5)
        turtle.right(120)


def solution_p10() -> None:
    draw_dashed_line(8, 12, 8)


if __name__ == "__main__":
    mini_project_dashed_lines()
