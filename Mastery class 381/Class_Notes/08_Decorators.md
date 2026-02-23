# Decorators

                - Source PDF: `../Source_PDFs/introduction-to-programming-with-python-part-8-nov-29-2023-decorators-docx.pdf`
                - Extracted text: `../Extracted_PDF_Text/introduction-to-programming-with-python-part-8-nov-29-2023-decorators-docx.md`
                - Suggested topics: Functions and Parameter Passing, Closures and State, Mutation and References, Decorators, Formatting and Type Conversions, Object-Oriented Programming

                ## Quick Study Notes
                - 1
- Decorators
- Recall that:
- A function can define a new function inside itself as well as return the function.
- def f(x):
- def sq(z):
- return z*z
- return sq(x)
- A function is a first-class object and so can be assigned to a variable.
- def f(x):
- def sq(z):
- return z*z
- return sq(x)
- g=f
- print(g(3))
- We get
- The name of a function is a pointer to the function object.
- So, if we write sum=0, this breaks the connection to the built-in sum function.
- These ideas allow us to define “decorator” functions in Python.
- Note: for a nice introduction see https://www.geeksforgeeks.org/decorators-in-
- python/ or https://www.programiz.com/python-programming/decorator
- 2
- A decorator is a function that creates a “wrapper” around another function.
- In Python, a decorator is a function that takes another function and extends or modifies its
- behavior without explicitly modifying its code.

                ## Exam-Focused Focus Points
                - Translate examples into small runnable snippets and test edge cases.
                - Identify where state changes happen (assignment, mutation, closures, generators).
                - Build one short summary per section in your own words before timed practice.
