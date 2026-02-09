"""
==============================================================================
CHAPTER 6: STRINGS AND FORMATTING
==============================================================================

LEARNING OBJECTIVES:
By the end of this chapter, you will be able to:
1. Understand strings as sequences of characters
2. Use string indexing and slicing
3. Apply common string methods
4. Format strings using f-strings, .format(), and % operator
5. Work with escape characters and raw strings
6. Validate and manipulate user input

==============================================================================
THEORY NOTES: STRINGS AS SEQUENCES
==============================================================================

A STRING is an ordered sequence of characters. In Python, strings are:
- IMMUTABLE: Cannot be changed after creation
- INDEXED: Each character has a position (starting from 0)
- ITERABLE: Can loop through characters

STRING INDEXING:
    text = "Python"
    
    Positive indices (left to right):
     P  y  t  h  o  n
     0  1  2  3  4  5
    
    Negative indices (right to left):
     P   y   t   h   o   n
    -6  -5  -4  -3  -2  -1
    
    text[0]   → 'P'   (first character)
    text[5]   → 'n'   (sixth character)
    text[-1]  → 'n'   (last character)
    text[-2]  → 'o'   (second to last)

STRING SLICING:
    text[start:end]        → characters from start to end-1
    text[start:end:step]   → with step size
    
    text[0:3]   → 'Pyt'    (indices 0, 1, 2)
    text[2:5]   → 'tho'    (indices 2, 3, 4)
    text[:3]    → 'Pyt'    (from beginning to index 2)
    text[3:]    → 'hon'    (from index 3 to end)
    text[::2]   → 'Pto'    (every other character)
    text[::-1]  → 'nohtyP' (reversed!)

==============================================================================
THEORY NOTES: STRING METHODS
==============================================================================

Strings have many built-in methods. Key ones:

CASE METHODS:
    s.upper()      → 'HELLO'    All uppercase
    s.lower()      → 'hello'    All lowercase
    s.capitalize() → 'Hello'    First letter uppercase
    s.title()      → 'Hello World'  Each word capitalized
    s.swapcase()   → 'hELLO'    Swap case

SEARCH METHODS:
    s.find(sub)      → index of first occurrence (-1 if not found)
    s.rfind(sub)     → index of last occurrence
    s.index(sub)     → like find, but raises error if not found
    s.count(sub)     → number of occurrences
    s.startswith(x)  → True/False
    s.endswith(x)    → True/False

TESTING METHODS (return True/False):
    s.isalpha()   → all alphabetic characters?
    s.isdigit()   → all digits?
    s.isalnum()   → all alphanumeric?
    s.isspace()   → all whitespace?
    s.isupper()   → all uppercase?
    s.islower()   → all lowercase?

MODIFICATION METHODS (return NEW string):
    s.strip()      → remove leading/trailing whitespace
    s.lstrip()     → remove leading whitespace
    s.rstrip()     → remove trailing whitespace
    s.replace(old, new)  → replace all occurrences
    s.split(sep)   → split into list
    sep.join(list) → join list into string

==============================================================================
THEORY NOTES: STRING FORMATTING
==============================================================================

Three ways to format strings:

1. F-STRINGS (Python 3.6+) - RECOMMENDED
    name = "Alice"
    age = 25
    print(f"Name: {name}, Age: {age}")
    print(f"In 5 years: {age + 5}")  # Expressions allowed!
    print(f"Pi: {3.14159:.2f}")      # Format specifiers

2. .format() METHOD
    print("Name: {}, Age: {}".format(name, age))
    print("Name: {0}, Age: {1}".format(name, age))
    print("Name: {n}, Age: {a}".format(n=name, a=age))

3. % OPERATOR (Old style, but still seen)
    print("Name: %s, Age: %d" % (name, age))

FORMAT SPECIFIERS (for numbers):
    {value:.2f}   → 2 decimal places (3.14)
    {value:10d}   → width 10, right-aligned
    {value:<10}   → width 10, left-aligned
    {value:^10}   → width 10, centered
    {value:,}     → thousands separator (1,000,000)
    {value:.2%}   → percentage (0.85 → 85.00%)

==============================================================================
WORKED EXAMPLES
==============================================================================
"""


def example_string_basics():
    """Demonstrates string indexing and slicing."""
    print("=== String Indexing and Slicing ===\n")
    
    text = "Python Programming"
    print(f"String: '{text}'")
    print(f"Length: {len(text)}")
    print()
    
    # Indexing
    print("Indexing:")
    print(f"  text[0] = '{text[0]}'")
    print(f"  text[7] = '{text[7]}'")
    print(f"  text[-1] = '{text[-1]}'")
    print(f"  text[-4] = '{text[-4]}'")
    print()
    
    # Slicing
    print("Slicing:")
    print(f"  text[0:6] = '{text[0:6]}'")
    print(f"  text[7:] = '{text[7:]}'")
    print(f"  text[:6] = '{text[:6]}'")
    print(f"  text[::2] = '{text[::2]}'")
    print(f"  text[::-1] = '{text[::-1]}'")


def example_string_methods():
    """Demonstrates common string methods."""
    print("=== String Methods ===\n")
    
    text = "  Hello, World!  "
    
    # Case methods
    print("Case methods:")
    print(f"  '{text.strip()}'.upper() = '{text.strip().upper()}'")
    print(f"  '{text.strip()}'.lower() = '{text.strip().lower()}'")
    print(f"  'hello'.capitalize() = '{'hello'.capitalize()}'")
    print(f"  'hello world'.title() = '{'hello world'.title()}'")
    print()
    
    # Search methods
    print("Search methods:")
    print(f"  '{text.strip()}'.find('o') = {text.strip().find('o')}")
    print(f"  '{text.strip()}'.count('o') = {text.strip().count('o')}")
    print(f"  '{text.strip()}'.startswith('Hello') = {text.strip().startswith('Hello')}")
    print()
    
    # Strip and split
    print("Strip and split:")
    print(f"  '{text}'.strip() = '{text.strip()}'")
    print(f"  'a,b,c'.split(',') = {'a,b,c'.split(',')}")
    print(f"  '-'.join(['a','b','c']) = {'-'.join(['a','b','c'])}")
    print()
    
    # Replace
    print("Replace:")
    print(f"  'Hello World'.replace('World', 'Python') = '{'Hello World'.replace('World', 'Python')}'")


def example_string_formatting():
    """Demonstrates string formatting techniques."""
    print("=== String Formatting ===\n")
    
    name = "Alice"
    age = 25
    pi = 3.14159265359
    
    # F-strings
    print("F-strings (recommended):")
    print(f"  f'Name: {{name}}' → f'Name: {name}'")
    print(f"  f'Age: {{age}}' → f'Age: {age}'")
    print(f"  f'Next year: {{age + 1}}' → f'Next year: {age + 1}'")
    print()
    
    # Number formatting
    print("Number formatting:")
    print(f"  f'{{pi:.2f}}' → '{pi:.2f}'")
    print(f"  f'{{pi:.4f}}' → '{pi:.4f}'")
    big_number = 1234567890
    print(f"  f'{{big_number:,}}' → '{big_number:,}'")
    ratio = 0.856
    print(f"  f'{{ratio:.1%}}' → '{ratio:.1%}'")
    print()
    
    # Width and alignment
    print("Width and alignment:")
    print(f"  f'{{name:>10}}' → '{name:>10}'  (right-aligned, width 10)")
    print(f"  f'{{name:<10}}' → '{name:<10}'  (left-aligned)")
    print(f"  f'{{name:^10}}' → '{name:^10}'  (centered)")


def example_escape_characters():
    """Demonstrates escape characters and raw strings."""
    print("=== Escape Characters ===\n")
    
    print("Common escape characters:")
    print("  \\n = newline")
    print("  Line1\\nLine2 →")
    print("Line1\nLine2")
    print()
    
    print("  \\t = tab")
    print("  Col1\\tCol2 →")
    print("Col1\tCol2")
    print()
    
    print("  \\\\ = backslash")
    print("  C:\\\\Users → C:\\Users")
    print()
    
    print("  \\' and \\\" = quotes")
    print("  'He said \\'hi\\'' → 'He said 'hi''")
    print()
    
    print("Raw strings (prefix r):")
    print("  r'C:\\new\\folder' doesn't interpret \\n as newline")
    print(r"  Result: C:\new\folder")


"""
==============================================================================
PRACTICE PROBLEMS
==============================================================================
"""

def practice_1_reverse_string():
    """
    EASY - Problem 1: Reverse a String
    Write a function that takes a string and returns it reversed.
    
    Example:
    reverse("hello") → "olleh"
    reverse("Python") → "nohtyP"
    """
    # YOUR CODE HERE
    pass


def practice_2_count_vowels():
    """
    EASY - Problem 2: Count Vowels
    Write a function that counts vowels (a,e,i,o,u) in a string.
    Should be case-insensitive.
    
    Example:
    count_vowels("Hello World") → 3
    count_vowels("Python") → 1
    """
    # YOUR CODE HERE
    pass


def practice_3_word_count():
    """
    MEDIUM - Problem 3: Word Counter
    Write a function that counts words in a string.
    Handle multiple spaces between words.
    
    Example:
    word_count("Hello World") → 2
    word_count("  Multiple   spaces  ") → 2
    """
    # YOUR CODE HERE
    pass


def practice_4_title_case():
    """
    MEDIUM - Problem 4: Custom Title Case
    Write a function that converts a string to title case,
    but keeps small words (a, an, the, in, of) lowercase
    unless they're the first word.
    
    Example:
    title_case("the lord of the rings") → "The Lord of the Rings"
    """
    # YOUR CODE HERE
    pass


def practice_5_palindrome():
    """
    MEDIUM - Problem 5: Palindrome Checker
    Check if a string is a palindrome (ignoring spaces and case).
    
    Example:
    is_palindrome("racecar") → True
    is_palindrome("A man a plan a canal Panama") → True
    is_palindrome("hello") → False
    """
    # YOUR CODE HERE
    pass


def practice_6_caesar_cipher():
    """
    HARD - Problem 6: Caesar Cipher
    Implement a Caesar cipher that shifts each letter by n positions.
    Keep non-letters unchanged.
    
    Example:
    caesar("abc", 1) → "bcd"
    caesar("xyz", 3) → "abc"
    caesar("Hello!", 1) → "Ifmmp!"
    """
    # YOUR CODE HERE
    pass


def practice_7_word_frequency():
    """
    HARD - Problem 7: Word Frequency Counter
    Count the frequency of each word in a text (case-insensitive).
    Return a dictionary.
    
    Example:
    word_frequency("the cat and the dog") → {"the": 2, "cat": 1, "and": 1, "dog": 1}
    """
    # YOUR CODE HERE
    pass


"""
==============================================================================
SOLUTIONS
==============================================================================
"""

def solution_1():
    def reverse(s):
        return s[::-1]
    
    print(f"reverse('hello') = {reverse('hello')}")
    print(f"reverse('Python') = {reverse('Python')}")


def solution_2():
    def count_vowels(s):
        vowels = "aeiouAEIOU"
        count = 0
        for char in s:
            if char in vowels:
                count += 1
        return count
    
    print(f"count_vowels('Hello World') = {count_vowels('Hello World')}")
    print(f"count_vowels('Python') = {count_vowels('Python')}")


def solution_3():
    def word_count(s):
        return len(s.split())
    
    print(f"word_count('Hello World') = {word_count('Hello World')}")
    print(f"word_count('  Multiple   spaces  ') = {word_count('  Multiple   spaces  ')}")


def solution_4():
    def title_case(s):
        small_words = {'a', 'an', 'the', 'in', 'of', 'and', 'or', 'but'}
        words = s.lower().split()
        result = []
        for i, word in enumerate(words):
            if i == 0 or word not in small_words:
                result.append(word.capitalize())
            else:
                result.append(word)
        return ' '.join(result)
    
    print(f"title_case('the lord of the rings') = '{title_case('the lord of the rings')}'")


def solution_5():
    def is_palindrome(s):
        # Remove spaces and convert to lowercase
        cleaned = s.replace(" ", "").lower()
        return cleaned == cleaned[::-1]
    
    print(f"is_palindrome('racecar') = {is_palindrome('racecar')}")
    print(f"is_palindrome('A man a plan a canal Panama') = {is_palindrome('A man a plan a canal Panama')}")
    print(f"is_palindrome('hello') = {is_palindrome('hello')}")


def solution_6():
    def caesar(text, shift):
        result = []
        for char in text:
            if char.isalpha():
                # Determine base (a or A)
                base = ord('a') if char.islower() else ord('A')
                # Shift and wrap around
                shifted = (ord(char) - base + shift) % 26 + base
                result.append(chr(shifted))
            else:
                result.append(char)
        return ''.join(result)
    
    print(f"caesar('abc', 1) = '{caesar('abc', 1)}'")
    print(f"caesar('xyz', 3) = '{caesar('xyz', 3)}'")
    print(f"caesar('Hello!', 1) = '{caesar('Hello!', 1)}'")


def solution_7():
    def word_frequency(text):
        words = text.lower().split()
        freq = {}
        for word in words:
            freq[word] = freq.get(word, 0) + 1
        return freq
    
    print(f"word_frequency('the cat and the dog') = {word_frequency('the cat and the dog')}")


"""
==============================================================================
COMMON MISTAKES AND DEBUGGING TIPS
==============================================================================

MISTAKE 1: Strings are IMMUTABLE
    s = "hello"
    s[0] = 'H'  # TypeError! Can't change strings
    
    FIX: Create a new string
    s = 'H' + s[1:]

MISTAKE 2: Index out of range
    s = "hello"
    s[10]  # IndexError!
    
    FIX: Check length first, or use try/except

MISTAKE 3: Off-by-one in slicing
    s = "hello"
    s[0:5]  # 'hello' - includes indices 0,1,2,3,4 (NOT 5)
    
    Remember: end index is EXCLUSIVE

MISTAKE 4: Forgetting methods return NEW strings
    s = "hello"
    s.upper()  # Returns 'HELLO' but doesn't change s
    print(s)   # Still 'hello'
    
    FIX: s = s.upper()

==============================================================================
END-OF-CHAPTER MINI-PROJECT: TEXT ANALYZER
==============================================================================
"""

def mini_project_text_analyzer():
    """
    Analyze text for various statistics and patterns.
    """
    print("=" * 50)
    print("       TEXT ANALYZER")
    print("=" * 50)
    
    text = input("\nEnter text to analyze:\n> ")
    
    # Basic stats
    char_count = len(text)
    char_no_space = len(text.replace(" ", ""))
    word_count = len(text.split())
    line_count = len(text.split('\n'))
    
    # Character analysis
    letters = sum(1 for c in text if c.isalpha())
    digits = sum(1 for c in text if c.isdigit())
    spaces = text.count(' ')
    vowels = sum(1 for c in text.lower() if c in 'aeiou')
    
    # Word analysis
    words = text.lower().split()
    if words:
        avg_word_len = sum(len(w) for w in words) / len(words)
        longest = max(words, key=len)
        shortest = min(words, key=len)
    
    print("\n" + "=" * 50)
    print("ANALYSIS RESULTS")
    print("=" * 50)
    
    print(f"\nCHARACTER STATISTICS:")
    print(f"  Total characters: {char_count}")
    print(f"  Characters (no spaces): {char_no_space}")
    print(f"  Letters: {letters}")
    print(f"  Digits: {digits}")
    print(f"  Spaces: {spaces}")
    print(f"  Vowels: {vowels}")
    
    print(f"\nWORD STATISTICS:")
    print(f"  Word count: {word_count}")
    if words:
        print(f"  Average word length: {avg_word_len:.2f}")
        print(f"  Longest word: '{longest}'")
        print(f"  Shortest word: '{shortest}'")
    
    print("=" * 50)


"""
==============================================================================
CHAPTER SUMMARY
==============================================================================

Key Concepts:
1. Strings are immutable sequences of characters
2. Indexing: s[0], s[-1]  Slicing: s[start:end:step]
3. String methods don't modify original (return new string)
4. F-strings are the recommended formatting method
5. Escape characters: \n, \t, \\, \', \"

Important Methods:
- Case: upper(), lower(), title(), capitalize()
- Search: find(), count(), startswith(), endswith()
- Test: isalpha(), isdigit(), isalnum(), isspace()
- Modify: strip(), split(), join(), replace()

==============================================================================
"""

if __name__ == "__main__":
    print("=" * 70)
    print("CHAPTER 6: STRINGS AND FORMATTING")
    print("=" * 70)
    print()
    
    example_string_basics()
    print()
    
    example_string_methods()
    print()
    
    example_string_formatting()
    print()
    
    example_escape_characters()
    print()
    
    print("=" * 70)
    print("Solutions available: solution_1() through solution_7()")
    print("Mini-project: mini_project_text_analyzer()")
    print("=" * 70)
