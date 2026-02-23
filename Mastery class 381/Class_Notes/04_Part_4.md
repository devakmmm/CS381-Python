# Part 4

                - Source PDF: `../Source_PDFs/introduction-to-programming-with-python-part-4-for-winter-2025-1-8-2025-docx.pdf`
                - Extracted text: `../Extracted_PDF_Text/introduction-to-programming-with-python-part-4-for-winter-2025-1-8-2025-docx.md`
                - Suggested topics: Functions and Parameter Passing, Closures and State, Mutation and References, Lambdas and Higher-Order Functions, Decorators, Formatting and Type Conversions, Object-Oriented Programming

                ## Quick Study Notes
                - 73
- New topic
- Modules and Functions
- We have already seen that Python provides built-in function that we can use:
- These functions are available directly from the interactive shell. But …. say we want to get the square
- root of a number. It would seem reasonable that Python would provide a function to do that as well.
- But when I try to use what I think should work, I get this:
- But the following will work.
- Why?
- “math” is a module (= a file) containing a number of mathematical functions.
- The “import” statement instructs Python to “load” the module and make these functions available for
- use.
- 74
- Which functions are available in the math module?
- We do it with the “dir” command:
- If we want to know what each one of these function does we use the “help” command:
- And it goes on and on ..
- You can also get help on a single function:
- 75
- How do we use functions in a module?
- There are three ways.
- 1. The way we just saw: This just makes the module available but we need to use the “dot” syntax to
- actually access the function.
- 2. We can import a single function from a module. The function is then available to be used “directly”
- like the len() function.

                ## Exam-Focused Focus Points
                - Translate examples into small runnable snippets and test edge cases.
                - Identify where state changes happen (assignment, mutation, closures, generators).
                - Build one short summary per section in your own words before timed practice.
