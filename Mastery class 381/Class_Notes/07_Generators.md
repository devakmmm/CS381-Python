# Generators

                - Source PDF: `../Source_PDFs/introduction-to-programming-with-python-part-7-12-5-2023-generators.pdf`
                - Extracted text: `../Extracted_PDF_Text/introduction-to-programming-with-python-part-7-12-5-2023-generators.md`
                - Suggested topics: Closures and State, Mutation and References, List and Dict Comprehensions, Lambdas and Higher-Order Functions, Generators and Coroutines, Formatting and Type Conversions, Object-Oriented Programming

                ## Quick Study Notes
                - 1
- Generators
- What is the difference between:
- 1. print(sum([1,2,3,4,5]))
- 2. print(sum(range(1,6)))
- 3. print(sum(i for i in range(1,6)))
- since they all print 15?
- Answer
- The three code snippets all compute and print the sum of numbers from 1 to 5, resulting in 15, but they
- differ in their implementation details, primarily around how they handle data in memory:
- 1. `print(sum([1,2,3,4,5]))`:
- - Data Structure: This uses a list `[1, 2, 3, 4, 5]` explicitly defined with all the elements in memory at
- once.
- - Memory Usage: The numbers are all stored in memory simultaneously, making this approach less
- memory-efficient for large data sets.
- - Clarity: It's very clear and straightforward, showing exactly which numbers are being summed.
- 2. `print(sum(range(1,6)))`:
- - Data Structure: `range(1, 6)` creates a range object that generates numbers on-the-fly from 1 to 5.
- - Memory Usage: More memory-efficient, as `range` does not store all the numbers at once but
- produces them one at a time as needed during the iteration.
- - Clarity: Still clear and concise, and the `range` function is commonly used in Python for generating
- sequences of numbers.
- 3. `print(sum(i for i in range(1,6)))`:
- - Data Structure: This uses a generator expression `(i for i in range(1, 6))` which also generates
- numbers on-the-fly.

                ## Exam-Focused Focus Points
                - Translate examples into small runnable snippets and test edge cases.
                - Identify where state changes happen (assignment, mutation, closures, generators).
                - Build one short summary per section in your own words before timed practice.
