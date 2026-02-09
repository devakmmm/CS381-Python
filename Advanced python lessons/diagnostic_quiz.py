"""
==============================================================================
DIAGNOSTIC QUIZ - PYTHON PROFICIENCY ASSESSMENT
==============================================================================

This diagnostic quiz tests your understanding of Python concepts from
the entire course. Complete it to assess your readiness.

INSTRUCTIONS:
1. Read each question carefully
2. Write your answer in the designated space
3. Run the file to check your answers
4. Review explanations for any missed questions

SCORING:
- 90-100%: Advanced - Ready for professional Python work
- 70-89%: Intermediate - Review specific topics
- 50-69%: Elementary - Revisit fundamentals
- Below 50%: Beginner - Start from Chapter 1

==============================================================================
"""


def run_quiz():
    """Run the interactive diagnostic quiz."""
    print("=" * 70)
    print("         PYTHON DIAGNOSTIC QUIZ")
    print("         Assess Your Python Proficiency")
    print("=" * 70)
    
    questions = get_questions()
    score = 0
    total = len(questions)
    answers_given = []
    
    print(f"\nThis quiz has {total} questions.")
    print("Type your answer and press Enter.\n")
    
    input("Press Enter to start...")
    print()
    
    for i, q in enumerate(questions, 1):
        print(f"Question {i}/{total}:")
        print(f"  {q['question']}")
        
        if q.get('code'):
            print(f"\n  Code:\n{q['code']}\n")
        
        if q.get('options'):
            for opt in q['options']:
                print(f"    {opt}")
        
        answer = input("\nYour answer: ").strip().lower()
        answers_given.append(answer)
        
        if answer == q['answer'].lower():
            print("✓ Correct!\n")
            score += 1
        else:
            print(f"✗ Incorrect. The answer is: {q['answer']}")
            print(f"  Explanation: {q['explanation']}\n")
        
        print("-" * 50)
    
    # Results
    percentage = (score / total) * 100
    
    print("\n" + "=" * 70)
    print("QUIZ RESULTS")
    print("=" * 70)
    print(f"\nScore: {score}/{total} ({percentage:.1f}%)")
    
    if percentage >= 90:
        print("\n🌟 ADVANCED - Excellent work!")
        print("You have strong Python proficiency and are ready for")
        print("professional-level Python development.")
    elif percentage >= 70:
        print("\n📘 INTERMEDIATE - Good progress!")
        print("You have a solid foundation. Review the topics you missed")
        print("to strengthen your skills.")
    elif percentage >= 50:
        print("\n📗 ELEMENTARY - Keep learning!")
        print("You understand basics but need more practice.")
        print("Focus on chapters 4-8 for improvement.")
    else:
        print("\n📕 BEGINNER - Start from the beginning!")
        print("Review chapters 1-4 to build a strong foundation.")
    
    # Show missed topics
    missed = []
    for i, q in enumerate(questions):
        if answers_given[i] != q['answer'].lower():
            missed.append(q['topic'])
    
    if missed:
        print("\nTopics to review:")
        for topic in set(missed):
            print(f"  • {topic}")
    
    return score, total


def get_questions():
    """Return the list of quiz questions."""
    return [
        # Chapter 1-2: Basics
        {
            "question": "What data type does input() always return?",
            "options": ["a) int", "b) float", "c) str", "d) bool"],
            "answer": "c",
            "explanation": "input() always returns a string. Use int() or float() to convert.",
            "topic": "Variables and Input (Ch 2)"
        },
        {
            "question": "What is the output of: print(type(5.0))",
            "options": ["a) <class 'int'>", "b) <class 'float'>", "c) <class 'str'>", "d) <class 'number'>"],
            "answer": "b",
            "explanation": "5.0 has a decimal point, making it a float.",
            "topic": "Data Types (Ch 2)"
        },
        
        # Chapter 3: Arithmetic
        {
            "question": "What is the result of: 17 // 5",
            "options": ["a) 3.4", "b) 3", "c) 4", "d) 2"],
            "answer": "b",
            "explanation": "// is integer division (floor division). 17 ÷ 5 = 3 remainder 2.",
            "topic": "Arithmetic Operations (Ch 3)"
        },
        {
            "question": "What does 17 % 5 return?",
            "options": ["a) 3", "b) 2", "c) 3.4", "d) 0"],
            "answer": "b",
            "explanation": "% is modulo (remainder). 17 = 5*3 + 2, so remainder is 2.",
            "topic": "Arithmetic Operations (Ch 3)"
        },
        
        # Chapter 4: Control Flow
        {
            "question": "What does range(3) generate?",
            "options": ["a) 1, 2, 3", "b) 0, 1, 2", "c) 0, 1, 2, 3", "d) 1, 2"],
            "answer": "b",
            "explanation": "range(3) generates 0, 1, 2 (3 numbers starting from 0).",
            "topic": "For Loops (Ch 4)"
        },
        {
            "question": "Which keyword exits a loop immediately?",
            "options": ["a) continue", "b) pass", "c) break", "d) return"],
            "answer": "c",
            "explanation": "break exits the loop. continue skips to next iteration.",
            "topic": "Loop Control (Ch 4)"
        },
        
        # Chapter 5: Functions
        {
            "question": "What does a function return if there's no return statement?",
            "options": ["a) 0", "b) ''", "c) False", "d) None"],
            "answer": "d",
            "explanation": "Functions without return (or with bare return) return None.",
            "topic": "Functions (Ch 5)"
        },
        {
            "question": "In def greet(name='World'), what is 'World'?",
            "options": ["a) A variable", "b) A default parameter", "c) A keyword argument", "d) A constant"],
            "answer": "b",
            "explanation": "It's a default parameter value used if no argument is passed.",
            "topic": "Function Parameters (Ch 5)"
        },
        
        # Chapter 6: Strings
        {
            "question": "What does 'hello'[1:4] return?",
            "options": ["a) 'hel'", "b) 'ell'", "c) 'ello'", "d) 'hell'"],
            "answer": "b",
            "explanation": "Slicing [1:4] gets indices 1, 2, 3 which is 'ell'.",
            "topic": "String Slicing (Ch 6)"
        },
        {
            "question": "What is 'hello'.upper()?",
            "options": ["a) 'Hello'", "b) 'HELLO'", "c) 'hello'", "d) Error"],
            "answer": "b",
            "explanation": "upper() converts all characters to uppercase.",
            "topic": "String Methods (Ch 6)"
        },
        
        # Chapter 7: Data Structures
        {
            "question": "Which is mutable: list, tuple, or both?",
            "options": ["a) List only", "b) Tuple only", "c) Both", "d) Neither"],
            "answer": "a",
            "explanation": "Lists are mutable (can be changed), tuples are immutable.",
            "topic": "Lists and Tuples (Ch 7)"
        },
        {
            "question": "What is {1, 2, 2, 3} in Python?",
            "options": ["a) List", "b) Tuple", "c) Set", "d) Dict"],
            "answer": "c",
            "explanation": "Curly braces with values (not key:value) create a set. {1, 2, 3}",
            "topic": "Sets (Ch 7)"
        },
        {
            "question": "How do you safely get a dict value that might not exist?",
            "options": ["a) dict[key]", "b) dict.get(key)", "c) dict.find(key)", "d) dict(key)"],
            "answer": "b",
            "explanation": "dict.get(key) returns None if key doesn't exist, avoiding KeyError.",
            "topic": "Dictionaries (Ch 7)"
        },
        
        # Chapter 8: Files and Exceptions
        {
            "question": "What mode opens a file for reading only?",
            "options": ["a) 'w'", "b) 'r'", "c) 'a'", "d) 'x'"],
            "answer": "b",
            "explanation": "'r' is read mode. 'w' writes (overwrites), 'a' appends.",
            "topic": "File Handling (Ch 8)"
        },
        {
            "question": "Which block always executes in try/except/finally?",
            "options": ["a) try", "b) except", "c) else", "d) finally"],
            "answer": "d",
            "explanation": "finally always runs, even if an exception occurred.",
            "topic": "Exception Handling (Ch 8)"
        },
        
        # Chapter 10: OOP
        {
            "question": "What method is called when creating a new object?",
            "options": ["a) __new__", "b) __init__", "c) __create__", "d) __start__"],
            "answer": "b",
            "explanation": "__init__ is the initializer/constructor called on object creation.",
            "topic": "Object-Oriented Programming (Ch 10)"
        },
        {
            "question": "What does 'self' refer to in a class method?",
            "options": ["a) The class", "b) The current instance", "c) The parent class", "d) Nothing specific"],
            "answer": "b",
            "explanation": "self refers to the current instance of the class.",
            "topic": "Classes (Ch 10)"
        },
        
        # Chapter 11: Iterators/Generators
        {
            "question": "What keyword is used in generator functions?",
            "options": ["a) return", "b) yield", "c) generate", "d) next"],
            "answer": "b",
            "explanation": "yield pauses the function and returns a value to the caller.",
            "topic": "Generators (Ch 11)"
        },
        {
            "question": "[x**2 for x in range(3)] produces:",
            "options": ["a) [0, 1, 4]", "b) [1, 4, 9]", "c) [0, 1, 2]", "d) [1, 2, 3]"],
            "answer": "a",
            "explanation": "range(3) is 0,1,2. Squared: 0,1,4.",
            "topic": "List Comprehensions (Ch 11)"
        },
        
        # Chapter 13: Performance
        {
            "question": "What is the Big-O of searching in a Python list?",
            "options": ["a) O(1)", "b) O(log n)", "c) O(n)", "d) O(n²)"],
            "answer": "c",
            "explanation": "List search (x in list) is O(n) - must check each element.",
            "topic": "Algorithm Complexity (Ch 13)"
        },
        
        # Chapter 15: Type Hints
        {
            "question": "What does Optional[str] mean?",
            "options": ["a) Must be str", "b) str or None", "c) List of str", "d) Empty str"],
            "answer": "b",
            "explanation": "Optional[str] means the value can be str or None.",
            "topic": "Type Hints (Ch 15)"
        }
    ]


"""
==============================================================================
WRITTEN ANSWER SECTION
==============================================================================

Answer these questions in your own words. Compare with the answers below.

1. Explain the difference between == and = in Python.

2. What happens when you call range(1, 10, 2)?

3. Why is 'with open()' better than just open()?

4. What is the difference between a list and a tuple?

5. Explain what a generator is and why you'd use one.

"""

WRITTEN_ANSWERS = """
==============================================================================
WRITTEN ANSWER KEY
==============================================================================

1. == vs =
   - = is ASSIGNMENT: puts a value into a variable (x = 5)
   - == is COMPARISON: checks if two values are equal (x == 5 → True/False)

2. range(1, 10, 2)
   - Generates: 1, 3, 5, 7, 9
   - Starts at 1, goes up to (but not including) 10, steps by 2

3. 'with open()' benefits:
   - Automatically closes the file when the block exits
   - Works even if an exception occurs
   - Cleaner code, no need for explicit close()

4. List vs Tuple:
   - List []: Mutable (can change), use for collections that change
   - Tuple (): Immutable (cannot change), use for fixed data
   - Tuples can be dict keys, lists cannot

5. Generators:
   - Functions that use 'yield' instead of 'return'
   - Generate values on-demand (lazy evaluation)
   - Memory efficient for large/infinite sequences
   - Maintain state between calls

==============================================================================
"""


def show_written_answers():
    """Display answers to written questions."""
    print(WRITTEN_ANSWERS)


"""
==============================================================================
CODING CHALLENGES
==============================================================================

Complete these coding challenges to test practical skills.
Solutions are provided at the bottom.
"""

def challenge_1_fizzbuzz():
    """
    CHALLENGE 1: FizzBuzz
    
    Print numbers 1-20. For multiples of 3, print "Fizz".
    For multiples of 5, print "Buzz". For both, print "FizzBuzz".
    
    YOUR CODE BELOW:
    """
    pass  # Replace with your solution


def challenge_2_palindrome():
    """
    CHALLENGE 2: Palindrome Checker
    
    Write a function that checks if a string is a palindrome
    (ignoring spaces and case).
    
    YOUR CODE BELOW:
    """
    def is_palindrome(s):
        pass  # Replace with your solution
    return is_palindrome


def challenge_3_word_count():
    """
    CHALLENGE 3: Word Counter
    
    Write a function that counts word frequency in a string.
    Return a dictionary of {word: count}.
    
    YOUR CODE BELOW:
    """
    def word_count(text):
        pass  # Replace with your solution
    return word_count


# ==============================================================================
# CHALLENGE SOLUTIONS
# ==============================================================================

def solution_challenge_1():
    """Solution for FizzBuzz."""
    for i in range(1, 21):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)


def solution_challenge_2():
    """Solution for Palindrome."""
    def is_palindrome(s):
        cleaned = ''.join(c.lower() for c in s if c.isalnum())
        return cleaned == cleaned[::-1]
    
    # Test
    print(f"is_palindrome('racecar'): {is_palindrome('racecar')}")
    print(f"is_palindrome('A man a plan a canal Panama'): {is_palindrome('A man a plan a canal Panama')}")
    print(f"is_palindrome('hello'): {is_palindrome('hello')}")


def solution_challenge_3():
    """Solution for Word Counter."""
    def word_count(text):
        words = text.lower().split()
        counts = {}
        for word in words:
            counts[word] = counts.get(word, 0) + 1
        return counts
    
    # Test
    text = "the quick brown fox jumps over the lazy dog the fox"
    print(f"word_count result: {word_count(text)}")


# ==============================================================================
# MAIN
# ==============================================================================

if __name__ == "__main__":
    print("\n" + "=" * 70)
    print("PYTHON DIAGNOSTIC QUIZ")
    print("=" * 70)
    print("\nOptions:")
    print("1. Take the quiz")
    print("2. View written question answers")
    print("3. View challenge solutions")
    print("4. Exit")
    
    choice = input("\nChoice: ").strip()
    
    if choice == "1":
        run_quiz()
    elif choice == "2":
        show_written_answers()
    elif choice == "3":
        print("\n--- Challenge 1: FizzBuzz ---")
        solution_challenge_1()
        print("\n--- Challenge 2: Palindrome ---")
        solution_challenge_2()
        print("\n--- Challenge 3: Word Count ---")
        solution_challenge_3()
    else:
        print("Goodbye!")
