# Part 6

                - Source PDF: `../Source_PDFs/introduction-to-programming-with-python-part-6-for-fall-2023-6-23-25-with-chart.pdf`
                - Extracted text: `../Extracted_PDF_Text/introduction-to-programming-with-python-part-6-for-fall-2023-6-23-25-with-chart.md`
                - Suggested topics: Closures and State, Mutation and References, List and Dict Comprehensions, Formatting and Type Conversions, Slicing and Indexing, Object-Oriented Programming

                ## Quick Study Notes
                - Dictionaries
- Think of an on-line dictionary. You type in a word and the dictionary returns one or more meanings
- of the word you entered.
- We can think of the dictionary as a “list” that is indexed by the “word” whose definition you seek and
- the value that is returned is the set of meaning associated with that word.
- Or …
- Think of an on-line phone book. You time in the name of the person whose phone number you want
- and the phone book app returns the associated number.
- We can model the above in Python using the dictionary.
- 130
- Here are some of the dictionary methods:
- S= dict() also s={}
- Create a new dictionary.
- len(d)
- Return the number of items in the dictionary d.
- d[key]
- Return the item of d with key key. Raises a KeyError if key is not in the map.
- d[key] = value
- Set d[key] to value.
- del d[key]
- Remove d[key] from d. Raises a KeyError if key is not in the map.
- key in d
- Return True if d has a key key, else False.
- key not in d
- Equivalent to not key in d.

                ## Exam-Focused Focus Points
                - Translate examples into small runnable snippets and test edge cases.
                - Identify where state changes happen (assignment, mutation, closures, generators).
                - Build one short summary per section in your own words before timed practice.
