# Part 5

                - Source PDF: `../Source_PDFs/introduction-to-programming-with-python-part-5-for-spring-2023-4-20-2023-b.pdf`
                - Extracted text: `../Extracted_PDF_Text/introduction-to-programming-with-python-part-5-for-spring-2023-4-20-2023-b.md`
                - Suggested topics: Functions and Parameter Passing, Mutation and References, List and Dict Comprehensions, Generators and Coroutines, Formatting and Type Conversions, Slicing and Indexing, Object-Oriented Programming

                ## Quick Study Notes
                - 110
- Problem:
- Ask the user for two integer n and m where m>n.
- Create a list x of size n. Populate the list with n random integers in the range 1through m.
- Problem:
- Modify the answer to the problem above so that all of the integers in list x are unique.
- 111
- Sets
- Like a list, a set is a “container” that gives us a place to store a collection of elements.
- Unlike a list, a set can contain only one copy of any element.
- We can use Python’s built-in set container to check for duplicates.
- We can create a set S with the following syntax:
- s=set([iterable])
- S=set() creates an initially empty set.
- If IT is some iterable (like a set) the s=set(IT) creates a set that is initialized with the elements of IT (for
- example a list)
- The set provides the following operations (among others):
- add(elem)
- Add element elem to the set.
- remove(elem)
- Remove element elem from the set. Raises KeyError if elem is not contained in the set.
- discard(elem)
- Remove element elem from the set if it is present.
- pop()
- Remove and return an arbitrary element from the set. Raises KeyError if the set is empty.

                ## Exam-Focused Focus Points
                - Translate examples into small runnable snippets and test edge cases.
                - Identify where state changes happen (assignment, mutation, closures, generators).
                - Build one short summary per section in your own words before timed practice.
