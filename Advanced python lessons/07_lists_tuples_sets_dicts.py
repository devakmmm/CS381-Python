"""
==============================================================================
CHAPTER 7: LISTS, TUPLES, SETS, AND DICTIONARIES
==============================================================================

LEARNING OBJECTIVES:
By the end of this chapter, you will be able to:
1. Create and manipulate lists (mutable sequences)
2. Use tuples for immutable sequences
3. Apply sets for unique elements and set operations
4. Work with dictionaries for key-value storage
5. Choose the appropriate data structure for each situation
6. Use list comprehensions for concise code

==============================================================================
THEORY NOTES: DATA STRUCTURES COMPARISON
==============================================================================

┌─────────────┬──────────┬─────────┬─────────────┬───────────────────────┐
│ Structure   │ Mutable? │ Ordered?│ Duplicates? │ Best Use              │
├─────────────┼──────────┼─────────┼─────────────┼───────────────────────│
│ List []     │ YES      │ YES     │ YES         │ Ordered collection    │
│ Tuple ()    │ NO       │ YES     │ YES         │ Immutable sequence    │
│ Set {}      │ YES      │ NO      │ NO          │ Unique items, math ops│
│ Dict {}     │ YES      │ YES*    │ Keys: NO    │ Key-value mapping     │
└─────────────┴──────────┴─────────┴─────────────┴───────────────────────┘
* Dict ordered by insertion order since Python 3.7

==============================================================================
THEORY NOTES: LISTS
==============================================================================

Lists are MUTABLE, ORDERED collections that can hold ANY type.

CREATING LISTS:
    numbers = [1, 2, 3, 4, 5]
    mixed = [1, "hello", 3.14, True]
    empty = []
    from_range = list(range(5))  # [0, 1, 2, 3, 4]

ACCESSING ELEMENTS:
    nums = [10, 20, 30, 40, 50]
    nums[0]    # 10 (first)
    nums[-1]   # 50 (last)
    nums[1:3]  # [20, 30] (slice)

MODIFYING LISTS:
    nums[0] = 100         # Change element
    nums.append(60)       # Add to end
    nums.insert(0, 5)     # Insert at index
    nums.extend([70, 80]) # Add multiple
    nums.remove(20)       # Remove by value
    nums.pop()            # Remove & return last
    nums.pop(0)           # Remove & return at index
    del nums[1]           # Delete at index
    nums.clear()          # Remove all

LIST METHODS:
    nums.sort()           # Sort in place
    nums.reverse()        # Reverse in place
    sorted(nums)          # Return sorted copy
    nums.index(30)        # Find index of value
    nums.count(20)        # Count occurrences
    len(nums)             # Length
    min(nums), max(nums)  # Min/max values
    sum(nums)             # Sum of numbers

==============================================================================
THEORY NOTES: TUPLES
==============================================================================

Tuples are IMMUTABLE, ORDERED sequences. Use for data that shouldn't change.

CREATING TUPLES:
    point = (3, 4)
    single = (42,)      # Note the comma for single-element tuple
    empty = ()
    from_list = tuple([1, 2, 3])

WHY USE TUPLES?
    - Immutability protects data
    - Faster than lists
    - Can be dictionary keys (lists cannot)
    - Signal intent: "this data doesn't change"

TUPLE UNPACKING:
    point = (3, 4)
    x, y = point         # x=3, y=4
    
    def get_stats():
        return min_val, max_val, avg  # Returns tuple
    
    minimum, maximum, average = get_stats()

==============================================================================
THEORY NOTES: SETS
==============================================================================

Sets are UNORDERED collections of UNIQUE elements.

CREATING SETS:
    colors = {"red", "green", "blue"}
    empty = set()     # NOT {} which is empty dict
    from_list = set([1, 2, 2, 3])  # {1, 2, 3} - duplicates removed

SET OPERATIONS:
    a = {1, 2, 3}
    b = {2, 3, 4}
    
    a | b    # Union: {1, 2, 3, 4}
    a & b    # Intersection: {2, 3}
    a - b    # Difference: {1}
    a ^ b    # Symmetric difference: {1, 4}

MODIFYING SETS:
    s.add(item)       # Add one item
    s.remove(item)    # Remove (error if missing)
    s.discard(item)   # Remove (no error if missing)
    s.pop()           # Remove arbitrary item
    s.clear()         # Remove all

USE CASES:
    - Remove duplicates: list(set(my_list))
    - Fast membership testing: item in my_set
    - Mathematical set operations

==============================================================================
THEORY NOTES: DICTIONARIES
==============================================================================

Dictionaries store KEY-VALUE pairs. Keys must be unique and immutable.

CREATING DICTS:
    person = {"name": "Alice", "age": 25, "city": "Boston"}
    empty = {}
    from_pairs = dict([("a", 1), ("b", 2)])

ACCESSING VALUES:
    person["name"]          # "Alice" (KeyError if missing)
    person.get("name")      # "Alice" (None if missing)
    person.get("x", "default")  # "default" if missing

MODIFYING DICTS:
    person["age"] = 26      # Update or add
    person["job"] = "Dev"   # Add new key
    del person["city"]      # Delete key
    person.pop("age")       # Remove & return value
    person.update({"x": 1}) # Merge another dict

DICT METHODS:
    person.keys()           # All keys
    person.values()         # All values
    person.items()          # All (key, value) pairs
    "name" in person        # Check if key exists
    len(person)             # Number of pairs

ITERATING:
    for key in person:                    # Keys only
    for key, value in person.items():     # Both
    for value in person.values():         # Values only

==============================================================================
THEORY NOTES: LIST COMPREHENSIONS
==============================================================================

List comprehensions create lists in a concise way.

SYNTAX:
    [expression for item in iterable if condition]

EXAMPLES:
    # Squares of 0-9
    squares = [x**2 for x in range(10)]
    
    # Even numbers only
    evens = [x for x in range(20) if x % 2 == 0]
    
    # Transform strings
    words = ["hello", "world"]
    upper = [w.upper() for w in words]
    
    # With condition
    [x for x in range(10) if x % 2 == 0]  # [0, 2, 4, 6, 8]

DICT/SET COMPREHENSIONS:
    # Dictionary
    squares_dict = {x: x**2 for x in range(5)}  # {0:0, 1:1, 2:4, 3:9, 4:16}
    
    # Set
    unique_lengths = {len(word) for word in words}

==============================================================================
WORKED EXAMPLES
==============================================================================
"""


def example_lists():
    """Demonstrates list operations."""
    print("=== Lists ===\n")
    
    # Creating and modifying
    fruits = ["apple", "banana", "cherry"]
    print(f"Original: {fruits}")
    
    fruits.append("date")
    print(f"After append: {fruits}")
    
    fruits.insert(1, "apricot")
    print(f"After insert at 1: {fruits}")
    
    fruits.remove("banana")
    print(f"After remove 'banana': {fruits}")
    
    last = fruits.pop()
    print(f"After pop (removed '{last}'): {fruits}")
    
    # Slicing
    numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    print(f"\nSlicing examples on {numbers}:")
    print(f"  [2:5] = {numbers[2:5]}")
    print(f"  [::2] = {numbers[::2]}")
    print(f"  [::-1] = {numbers[::-1]}")
    
    # List operations
    nums = [3, 1, 4, 1, 5, 9, 2, 6]
    print(f"\nOperations on {nums}:")
    print(f"  sorted(): {sorted(nums)}")
    print(f"  sum(): {sum(nums)}")
    print(f"  min/max: {min(nums)}, {max(nums)}")


def example_tuples():
    """Demonstrates tuple usage."""
    print("=== Tuples ===\n")
    
    # Creating tuples
    point = (3, 4)
    rgb = (255, 128, 0)
    
    print(f"Point: {point}")
    print(f"RGB: {rgb}")
    
    # Tuple unpacking
    x, y = point
    r, g, b = rgb
    print(f"\nUnpacked point: x={x}, y={y}")
    print(f"Unpacked RGB: R={r}, G={g}, B={b}")
    
    # Returning multiple values
    def divide_with_remainder(a, b):
        return a // b, a % b  # Returns tuple
    
    quotient, remainder = divide_with_remainder(17, 5)
    print(f"\n17 ÷ 5 = {quotient} remainder {remainder}")
    
    # Tuples are immutable
    print(f"\nTuples are immutable:")
    print(f"  point[0] = {point[0]}  (can read)")
    print(f"  point[0] = 5  # Would raise TypeError!")


def example_sets():
    """Demonstrates set operations."""
    print("=== Sets ===\n")
    
    # Creating sets (duplicates removed)
    numbers = {1, 2, 2, 3, 3, 3, 4}
    print(f"Set from {{1,2,2,3,3,3,4}}: {numbers}")
    
    # Set from list (removes duplicates)
    items = [1, 2, 2, 3, 3, 4]
    unique = set(items)
    print(f"Set from list {items}: {unique}")
    
    # Set operations
    a = {1, 2, 3, 4}
    b = {3, 4, 5, 6}
    
    print(f"\nSet operations with A={a} and B={b}:")
    print(f"  Union (A | B): {a | b}")
    print(f"  Intersection (A & B): {a & b}")
    print(f"  Difference (A - B): {a - b}")
    print(f"  Symmetric Diff (A ^ B): {a ^ b}")
    
    # Membership testing (very fast with sets)
    print(f"\nMembership: 3 in A? {3 in a}")


def example_dicts():
    """Demonstrates dictionary operations."""
    print("=== Dictionaries ===\n")
    
    # Creating a dictionary
    student = {
        "name": "Alice",
        "age": 20,
        "grades": [85, 90, 78],
        "active": True
    }
    
    print(f"Student: {student}")
    
    # Accessing values
    print(f"\nAccessing values:")
    print(f"  student['name'] = {student['name']}")
    print(f"  student.get('age') = {student.get('age')}")
    print(f"  student.get('gpa', 0.0) = {student.get('gpa', 0.0)}")
    
    # Modifying
    student["age"] = 21
    student["major"] = "CS"
    print(f"\nAfter modification: {student}")
    
    # Iterating
    print(f"\nIterating over dict:")
    for key, value in student.items():
        print(f"  {key}: {value}")


def example_comprehensions():
    """Demonstrates list/dict/set comprehensions."""
    print("=== Comprehensions ===\n")
    
    # List comprehension
    squares = [x**2 for x in range(6)]
    print(f"Squares: {squares}")
    
    evens = [x for x in range(10) if x % 2 == 0]
    print(f"Evens: {evens}")
    
    # With transformation
    words = ["hello", "world", "python"]
    upper = [w.upper() for w in words]
    print(f"Uppercase: {upper}")
    
    # Dict comprehension
    square_dict = {x: x**2 for x in range(5)}
    print(f"\nSquare dict: {square_dict}")
    
    # Set comprehension
    lengths = {len(w) for w in ["cat", "dog", "elephant", "bee"]}
    print(f"Word lengths (unique): {lengths}")


"""
==============================================================================
PRACTICE PROBLEMS
==============================================================================
"""

def practice_1_list_stats():
    """
    EASY - Problem 1: List Statistics
    Write a function that takes a list of numbers and returns
    a dictionary with: min, max, sum, average, count.
    """
    # YOUR CODE HERE
    pass


def practice_2_remove_duplicates():
    """
    EASY - Problem 2: Remove Duplicates
    Write a function that removes duplicates from a list
    while preserving order.
    """
    # YOUR CODE HERE
    pass


def practice_3_merge_dicts():
    """
    MEDIUM - Problem 3: Merge Dictionaries
    Merge two dictionaries. If a key exists in both,
    add the values together.
    
    Example:
    merge({"a": 1, "b": 2}, {"b": 3, "c": 4}) → {"a": 1, "b": 5, "c": 4}
    """
    # YOUR CODE HERE
    pass


def practice_4_group_by():
    """
    MEDIUM - Problem 4: Group By
    Group a list of strings by their first letter.
    
    Example:
    group_by(["apple", "ant", "banana", "bear"]) → 
    {"a": ["apple", "ant"], "b": ["banana", "bear"]}
    """
    # YOUR CODE HERE
    pass


def practice_5_matrix_ops():
    """
    HARD - Problem 5: Matrix Operations
    Implement functions for a 2D list (matrix):
    - transpose(matrix): swap rows and columns
    - matrix_add(a, b): add two matrices
    - matrix_multiply(a, b): multiply two matrices
    """
    # YOUR CODE HERE
    pass


"""
==============================================================================
SOLUTIONS
==============================================================================
"""

def solution_1():
    def list_stats(numbers):
        if not numbers:
            return None
        return {
            "min": min(numbers),
            "max": max(numbers),
            "sum": sum(numbers),
            "average": sum(numbers) / len(numbers),
            "count": len(numbers)
        }
    
    nums = [1, 5, 3, 9, 2]
    print(f"Stats for {nums}: {list_stats(nums)}")


def solution_2():
    def remove_duplicates(lst):
        seen = set()
        result = []
        for item in lst:
            if item not in seen:
                seen.add(item)
                result.append(item)
        return result
    
    test = [1, 2, 2, 3, 1, 4, 3, 5]
    print(f"Remove duplicates from {test}: {remove_duplicates(test)}")


def solution_3():
    def merge_dicts(d1, d2):
        result = d1.copy()
        for key, value in d2.items():
            if key in result:
                result[key] += value
            else:
                result[key] = value
        return result
    
    a = {"a": 1, "b": 2}
    b = {"b": 3, "c": 4}
    print(f"Merge {a} and {b}: {merge_dicts(a, b)}")


def solution_4():
    def group_by(strings):
        result = {}
        for s in strings:
            first = s[0].lower()
            if first not in result:
                result[first] = []
            result[first].append(s)
        return result
    
    words = ["apple", "ant", "banana", "bear", "cherry"]
    print(f"Group by first letter: {group_by(words)}")


def solution_5():
    def transpose(matrix):
        rows = len(matrix)
        cols = len(matrix[0])
        return [[matrix[r][c] for r in range(rows)] for c in range(cols)]
    
    def matrix_add(a, b):
        return [[a[i][j] + b[i][j] for j in range(len(a[0]))] for i in range(len(a))]
    
    m = [[1, 2], [3, 4], [5, 6]]
    print(f"Original: {m}")
    print(f"Transposed: {transpose(m)}")


"""
==============================================================================
MINI-PROJECT: CONTACT BOOK
==============================================================================
"""

def mini_project_contact_book():
    """
    A contact book using dictionaries.
    """
    contacts = {}
    
    print("=" * 50)
    print("         CONTACT BOOK")
    print("=" * 50)
    
    while True:
        print("\n1. Add contact")
        print("2. Search contact")
        print("3. Delete contact")
        print("4. List all")
        print("5. Exit")
        
        choice = input("\nChoice: ").strip()
        
        if choice == "1":
            name = input("Name: ").strip()
            phone = input("Phone: ").strip()
            email = input("Email: ").strip()
            contacts[name] = {"phone": phone, "email": email}
            print(f"Added {name}!")
            
        elif choice == "2":
            name = input("Search name: ").strip()
            if name in contacts:
                c = contacts[name]
                print(f"\n{name}:")
                print(f"  Phone: {c['phone']}")
                print(f"  Email: {c['email']}")
            else:
                print("Contact not found.")
                
        elif choice == "3":
            name = input("Name to delete: ").strip()
            if name in contacts:
                del contacts[name]
                print("Deleted!")
            else:
                print("Contact not found.")
                
        elif choice == "4":
            if contacts:
                print("\nAll Contacts:")
                for name, info in contacts.items():
                    print(f"  {name}: {info['phone']}")
            else:
                print("No contacts.")
                
        elif choice == "5":
            print("Goodbye!")
            break


"""
==============================================================================
CHAPTER SUMMARY
==============================================================================

Data Structures:
- LIST []: Mutable, ordered, allows duplicates. Use for collections.
- TUPLE (): Immutable, ordered. Use for fixed data, multiple returns.
- SET {}: Mutable, unordered, unique items. Use for membership, math ops.
- DICT {k:v}: Mutable, key-value pairs. Use for lookups, structured data.

Key Operations:
- Lists: append, extend, insert, remove, pop, sort, slice
- Tuples: indexing, slicing, unpacking
- Sets: add, remove, union |, intersection &, difference -
- Dicts: get, keys, values, items, update

Comprehensions:
- List: [expr for x in iterable if condition]
- Dict: {k: v for x in iterable}
- Set: {expr for x in iterable}

==============================================================================
"""

if __name__ == "__main__":
    print("=" * 70)
    print("CHAPTER 7: LISTS, TUPLES, SETS, AND DICTIONARIES")
    print("=" * 70)
    print()
    
    example_lists()
    print()
    
    example_tuples()
    print()
    
    example_sets()
    print()
    
    example_dicts()
    print()
    
    example_comprehensions()
    print()
    
    print("=" * 70)
    print("Solutions: solution_1() through solution_5()")
    print("Mini-project: mini_project_contact_book()")
    print("=" * 70)
