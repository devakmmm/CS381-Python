"""
Chapter 00: Diagnostic Quiz (No stakes, just guidance)

Learning Objectives
- Identify your current comfort level with Python basics.
- Spot gaps before starting the full course.
- Practice reading and predicting code behavior.

Theory Notes (Short)
- A diagnostic quiz is not about grades; it's a tool to reveal what you already know.
- For each question, attempt an answer first, then compare to the explanation.
- If many items feel unfamiliar, start from Chapter 01 and move slowly.

Worked Example (How to use this file)
- Run this file to take a short interactive quiz.
- Or just read the questions and answers.

Practice Problems (Diagnostic Questions)
1) [Easy] What is the difference between a program and a script?
2) [Easy] Predict the output:
   x = 3
   x = x + 2
   print(x)
3) [Easy] What does input() return (type)?
4) [Easy] Which is a valid variable name: 2cats, cats2, cats-2?
5) [Medium] Predict the output:
   for i in range(3):
       print(i)
6) [Medium] What is a list, and how is it different from a tuple?
7) [Medium] Why can dividing integers produce a float in Python 3?
8) [Hard] Predict the output:
   total = 0
   n = 1
   while n <= 3:
       total += n
       n += 1
   print(total)
9) [Hard] What is the purpose of a function parameter?
10) [Hard] Explain, in words, what Big-O describes.

Answers (Brief Explanations)
1) A program is a set of instructions to solve a task; a script is usually a smaller program often run directly without compilation.
2) Output is 5.
3) input() returns a string (str).
4) cats2 is valid; others are not valid Python identifiers.
5) Outputs 0, 1, 2 on separate lines.
6) A list is mutable; a tuple is immutable. Both are ordered collections.
7) / is true division in Python 3, producing float results.
8) Output is 6 (1 + 2 + 3).
9) A parameter lets a function accept input values and generalize behavior.
10) Big-O describes how runtime or memory use grows with input size.

Common Mistakes + Debugging Tips
- Skipping the quiz or rushing through explanations reduces its value.
- If an answer surprised you, mark it and revisit the relevant chapter.

Mini-Project (Reflection Starter)
- Write a short note answering:
  * What topics felt easiest?
  * What topics felt hardest?
  * How much time can you commit weekly?

This chapter has no code-heavy project by design; it's a calibration step.
"""

from typing import List, Tuple


def run_quiz() -> None:
    """Run a short, low-stakes diagnostic quiz in the terminal."""
    questions: List[Tuple[str, str]] = [
        ("What is the difference between a program and a script?",
         "A program is a set of instructions to solve a task; a script is usually a smaller program often run directly."),
        ("Predict the output: x = 3; x = x + 2; print(x)", "5"),
        ("What does input() return (type)?", "It returns a string (str)."),
        ("Which is a valid variable name: 2cats, cats2, cats-2?", "cats2"),
        ("Predict the output: for i in range(3): print(i)", "0 1 2 on separate lines"),
        ("What is a list, and how is it different from a tuple?", "List is mutable; tuple is immutable."),
        ("Why can dividing integers produce a float in Python 3?", "/ is true division."),
        ("Predict the output of a while loop summing 1..3", "6"),
        ("What is the purpose of a function parameter?", "To accept input values and generalize behavior."),
        ("Explain what Big-O describes.", "How runtime or memory grows with input size."),
    ]

    print("Diagnostic Quiz (10 questions)\n")
    score = 0
    for i, (q, a) in enumerate(questions, start=1):
        print(f"Q{i}. {q}")
        user = input("Your answer (or press Enter to skip): ").strip()
        print(f"Suggested answer: {a}\n")
        if user:
            # Loose scoring: give a point if they typed anything meaningful.
            score += 1

    print(f"You attempted {score} out of {len(questions)} questions.")
    print("If many items were unfamiliar, start at Chapter 01 and move slowly.")


if __name__ == "__main__":
    run_quiz()
