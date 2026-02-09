"""
==============================================================================
CHAPTER 8: FILES AND EXCEPTION HANDLING
==============================================================================

LEARNING OBJECTIVES:
By the end of this chapter, you will be able to:
1. Read and write text files
2. Use context managers (with statement)
3. Handle exceptions with try/except/finally
4. Create custom exceptions
5. Work with file paths and directories
6. Parse and write CSV and JSON files

==============================================================================
THEORY NOTES: FILE HANDLING
==============================================================================

FILES allow programs to persist data beyond program execution.

OPENING FILES:
    file = open(filename, mode)
    
    MODES:
    'r'  - Read (default). File must exist.
    'w'  - Write. Creates new or truncates existing.
    'a'  - Append. Creates new or appends to existing.
    'x'  - Exclusive creation. Fails if file exists.
    'b'  - Binary mode (add to above: 'rb', 'wb')
    't'  - Text mode (default)
    '+'  - Read and write ('r+', 'w+')

CONTEXT MANAGERS (RECOMMENDED):
    with open(filename, mode) as file:
        # Work with file
    # File automatically closed when block exits

WHY USE 'with'?
    - Automatically closes file (even if error occurs)
    - Cleaner code
    - Prevents resource leaks

READING FILES:
    # Read entire file
    content = file.read()
    
    # Read line by line
    line = file.readline()
    
    # Read all lines into list
    lines = file.readlines()
    
    # Iterate lines (memory efficient)
    for line in file:
        print(line)

WRITING FILES:
    file.write("text")      # Write string
    file.writelines(list)   # Write list of strings (no newlines added!)

==============================================================================
THEORY NOTES: EXCEPTION HANDLING
==============================================================================

EXCEPTIONS are errors that occur during program execution.

TRY/EXCEPT SYNTAX:
    try:
        # Code that might fail
        risky_operation()
    except SomeError:
        # Handle specific error
    except (Error1, Error2):
        # Handle multiple error types
    except Exception as e:
        # Handle any exception, access error message
        print(f"Error: {e}")
    else:
        # Runs if NO exception occurred
    finally:
        # ALWAYS runs (cleanup code)

COMMON EXCEPTIONS:
    FileNotFoundError  - File doesn't exist
    ValueError         - Wrong value type
    TypeError          - Wrong type for operation
    KeyError           - Dict key not found
    IndexError         - List index out of range
    ZeroDivisionError  - Division by zero
    PermissionError    - No permission to access file

RAISING EXCEPTIONS:
    raise ValueError("Invalid input")
    raise CustomError("Something went wrong")

==============================================================================
WORKED EXAMPLES
==============================================================================
"""

import os


def example_reading_files():
    """Demonstrates different ways to read files."""
    print("=== Reading Files ===\n")
    
    # Create a sample file to work with
    sample_content = """Line 1: Hello World
Line 2: Python is great
Line 3: File handling is useful
Line 4: The end"""
    
    with open("sample.txt", "w") as f:
        f.write(sample_content)
    
    # Method 1: Read entire file
    print("Method 1 - read() entire file:")
    with open("sample.txt", "r") as f:
        content = f.read()
        print(f"  Content length: {len(content)} characters")
        print(f"  First 30 chars: '{content[:30]}...'")
    
    # Method 2: Read line by line
    print("\nMethod 2 - readline():")
    with open("sample.txt", "r") as f:
        line1 = f.readline()
        line2 = f.readline()
        print(f"  First line: '{line1.strip()}'")
        print(f"  Second line: '{line2.strip()}'")
    
    # Method 3: Read all lines into list
    print("\nMethod 3 - readlines():")
    with open("sample.txt", "r") as f:
        lines = f.readlines()
        print(f"  Number of lines: {len(lines)}")
        print(f"  Lines: {[l.strip() for l in lines]}")
    
    # Method 4: Iterate (most memory efficient)
    print("\nMethod 4 - Iterate:")
    with open("sample.txt", "r") as f:
        for i, line in enumerate(f, 1):
            print(f"  Line {i}: {line.strip()}")
    
    # Cleanup
    os.remove("sample.txt")


def example_writing_files():
    """Demonstrates different ways to write files."""
    print("=== Writing Files ===\n")
    
    # Write mode - creates/overwrites
    print("Write mode ('w'):")
    with open("output.txt", "w") as f:
        f.write("First line\n")
        f.write("Second line\n")
    
    with open("output.txt", "r") as f:
        print(f"  Contents: {f.read()}")
    
    # Append mode - adds to end
    print("Append mode ('a'):")
    with open("output.txt", "a") as f:
        f.write("Third line (appended)\n")
    
    with open("output.txt", "r") as f:
        print(f"  Contents: {f.read()}")
    
    # Write multiple lines
    print("Write list of lines:")
    lines = ["Apple\n", "Banana\n", "Cherry\n"]
    with open("fruits.txt", "w") as f:
        f.writelines(lines)
    
    with open("fruits.txt", "r") as f:
        print(f"  Contents: {f.read()}")
    
    # Cleanup
    os.remove("output.txt")
    os.remove("fruits.txt")


def example_exception_handling():
    """Demonstrates exception handling patterns."""
    print("=== Exception Handling ===\n")
    
    # Basic try/except
    print("Basic try/except:")
    try:
        result = 10 / 0
    except ZeroDivisionError:
        print("  Caught: Cannot divide by zero!")
    
    # Multiple exception types
    print("\nMultiple exceptions:")
    def risky_operation(x):
        try:
            result = 10 / int(x)
            return result
        except ZeroDivisionError:
            return "Cannot divide by zero"
        except ValueError:
            return "Invalid number"
    
    print(f"  risky_operation('2'): {risky_operation('2')}")
    print(f"  risky_operation('0'): {risky_operation('0')}")
    print(f"  risky_operation('abc'): {risky_operation('abc')}")
    
    # try/except/else/finally
    print("\nFull try/except/else/finally:")
    def process_file(filename):
        try:
            with open(filename, "r") as f:
                data = f.read()
        except FileNotFoundError:
            print(f"  Error: '{filename}' not found")
            return None
        else:
            print(f"  Success: Read {len(data)} characters")
            return data
        finally:
            print("  Finally block always executes")
    
    process_file("nonexistent.txt")
    
    # Catching exception details
    print("\nAccessing exception details:")
    try:
        x = int("not a number")
    except ValueError as e:
        print(f"  Exception type: {type(e).__name__}")
        print(f"  Exception message: {e}")


def example_file_paths():
    """Demonstrates working with file paths."""
    print("=== File Paths ===\n")
    
    # Current working directory
    print(f"Current directory: {os.getcwd()}")
    
    # Join paths (platform-independent)
    path = os.path.join("folder", "subfolder", "file.txt")
    print(f"Joined path: {path}")
    
    # Path components
    full_path = "/home/user/documents/report.pdf"
    print(f"\nPath components of '{full_path}':")
    print(f"  Directory: {os.path.dirname(full_path)}")
    print(f"  Filename: {os.path.basename(full_path)}")
    print(f"  Name without ext: {os.path.splitext(full_path)[0]}")
    print(f"  Extension: {os.path.splitext(full_path)[1]}")
    
    # Check existence
    print(f"\nPath existence:")
    print(f"  os.path.exists('.'): {os.path.exists('.')}")
    print(f"  os.path.isfile('.'): {os.path.isfile('.')}")
    print(f"  os.path.isdir('.'): {os.path.isdir('.')}")


def example_csv_handling():
    """Demonstrates reading and writing CSV files."""
    print("=== CSV Files ===\n")
    import csv
    
    # Write CSV
    data = [
        ["Name", "Age", "City"],
        ["Alice", 25, "Boston"],
        ["Bob", 30, "Seattle"],
        ["Charlie", 35, "Denver"]
    ]
    
    with open("data.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(data)
    
    print("Written CSV file")
    
    # Read CSV
    print("\nReading CSV:")
    with open("data.csv", "r") as f:
        reader = csv.reader(f)
        for row in reader:
            print(f"  {row}")
    
    # Read as dictionaries
    print("\nReading as DictReader:")
    with open("data.csv", "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            print(f"  {row}")
    
    os.remove("data.csv")


def example_json_handling():
    """Demonstrates reading and writing JSON files."""
    print("=== JSON Files ===\n")
    import json
    
    # Python dict to JSON
    data = {
        "name": "Alice",
        "age": 25,
        "hobbies": ["reading", "coding", "hiking"],
        "address": {"city": "Boston", "zip": "02101"}
    }
    
    # Write JSON
    with open("data.json", "w") as f:
        json.dump(data, f, indent=2)
    
    print("Written JSON file:")
    with open("data.json", "r") as f:
        print(f.read())
    
    # Read JSON
    with open("data.json", "r") as f:
        loaded = json.load(f)
    
    print(f"\nLoaded data: {loaded}")
    print(f"Name: {loaded['name']}")
    print(f"Hobbies: {loaded['hobbies']}")
    
    os.remove("data.json")


"""
==============================================================================
PRACTICE PROBLEMS
==============================================================================
"""

def practice_1_line_counter():
    """
    EASY - Problem 1: Line Counter
    Write a function that counts lines, words, and characters in a file.
    """
    pass


def practice_2_find_replace():
    """
    MEDIUM - Problem 2: Find and Replace
    Write a function that finds and replaces text in a file.
    """
    pass


def practice_3_log_parser():
    """
    HARD - Problem 3: Log Parser
    Parse a log file and extract entries by level (INFO, WARNING, ERROR).
    """
    pass


"""
==============================================================================
SOLUTIONS
==============================================================================
"""

def solution_1():
    def count_file_stats(filename):
        try:
            with open(filename, 'r') as f:
                content = f.read()
                lines = content.count('\n') + (1 if content else 0)
                words = len(content.split())
                chars = len(content)
                return {"lines": lines, "words": words, "characters": chars}
        except FileNotFoundError:
            return None
    
    # Demo
    with open("test.txt", "w") as f:
        f.write("Hello World\nThis is a test\nThree lines total")
    
    print(f"Stats: {count_file_stats('test.txt')}")
    os.remove("test.txt")


def solution_2():
    def find_replace(filename, old, new):
        with open(filename, 'r') as f:
            content = f.read()
        count = content.count(old)
        content = content.replace(old, new)
        with open(filename, 'w') as f:
            f.write(content)
        return count
    
    # Demo
    with open("test.txt", "w") as f:
        f.write("Hello World! Hello Python!")
    
    replaced = find_replace("test.txt", "Hello", "Hi")
    print(f"Replaced {replaced} occurrences")
    
    with open("test.txt", "r") as f:
        print(f"Result: {f.read()}")
    os.remove("test.txt")


def solution_3():
    def parse_logs(filename):
        logs = {"INFO": [], "WARNING": [], "ERROR": []}
        with open(filename, 'r') as f:
            for line in f:
                for level in logs.keys():
                    if level in line:
                        logs[level].append(line.strip())
                        break
        return logs
    
    # Demo
    with open("test.log", "w") as f:
        f.write("2024-01-01 INFO: Server started\n")
        f.write("2024-01-01 WARNING: High memory usage\n")
        f.write("2024-01-01 ERROR: Connection failed\n")
        f.write("2024-01-01 INFO: Request processed\n")
    
    logs = parse_logs("test.log")
    for level, entries in logs.items():
        print(f"{level}: {len(entries)} entries")
    os.remove("test.log")


"""
==============================================================================
MINI-PROJECT: SIMPLE DATABASE
==============================================================================
"""

def mini_project_file_database():
    """
    A simple file-based database for storing records.
    """
    import json
    
    DB_FILE = "database.json"
    
    def load_db():
        try:
            with open(DB_FILE, "r") as f:
                return json.load(f)
        except FileNotFoundError:
            return {"records": []}
    
    def save_db(data):
        with open(DB_FILE, "w") as f:
            json.dump(data, f, indent=2)
    
    print("=" * 50)
    print("     SIMPLE FILE DATABASE")
    print("=" * 50)
    
    db = load_db()
    
    while True:
        print("\n1. Add record")
        print("2. View all records")
        print("3. Search records")
        print("4. Delete record")
        print("5. Exit")
        
        choice = input("\nChoice: ").strip()
        
        if choice == "1":
            name = input("Name: ")
            value = input("Value: ")
            db["records"].append({"name": name, "value": value})
            save_db(db)
            print("Record added!")
            
        elif choice == "2":
            if db["records"]:
                for i, rec in enumerate(db["records"], 1):
                    print(f"  {i}. {rec['name']}: {rec['value']}")
            else:
                print("No records.")
                
        elif choice == "3":
            query = input("Search: ").lower()
            found = [r for r in db["records"] if query in r["name"].lower()]
            for r in found:
                print(f"  {r['name']}: {r['value']}")
                
        elif choice == "4":
            idx = int(input("Record number to delete: ")) - 1
            if 0 <= idx < len(db["records"]):
                deleted = db["records"].pop(idx)
                save_db(db)
                print(f"Deleted: {deleted['name']}")
                
        elif choice == "5":
            print("Goodbye!")
            if os.path.exists(DB_FILE):
                os.remove(DB_FILE)
            break


"""
==============================================================================
CHAPTER SUMMARY
==============================================================================

File Handling:
- Use 'with open()' for automatic cleanup
- Modes: 'r' (read), 'w' (write), 'a' (append)
- read(), readline(), readlines() for reading
- write(), writelines() for writing

Exception Handling:
- try/except/else/finally structure
- Catch specific exceptions when possible
- Use 'as e' to access exception details
- 'finally' always executes (cleanup)

Common File Operations:
- csv module for CSV files
- json module for JSON files
- os.path for path manipulation

==============================================================================
"""

if __name__ == "__main__":
    print("=" * 70)
    print("CHAPTER 8: FILES AND EXCEPTION HANDLING")
    print("=" * 70)
    print()
    
    example_reading_files()
    print()
    
    example_writing_files()
    print()
    
    example_exception_handling()
    print()
    
    example_file_paths()
    print()
    
    example_csv_handling()
    print()
    
    example_json_handling()
    print()
    
    print("=" * 70)
    print("Solutions: solution_1(), solution_2(), solution_3()")
    print("Mini-project: mini_project_file_database()")
    print("=" * 70)
