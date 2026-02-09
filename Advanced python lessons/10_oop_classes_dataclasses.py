"""
==============================================================================
CHAPTER 10: OBJECT-ORIENTED PROGRAMMING, CLASSES, AND DATACLASSES
==============================================================================

LEARNING OBJECTIVES:
By the end of this chapter, you will be able to:
1. Understand OOP concepts: encapsulation, inheritance, polymorphism
2. Define classes with attributes and methods
3. Use __init__, __str__, __repr__ special methods
4. Implement inheritance and method overriding
5. Use dataclasses for cleaner data structures
6. Apply OOP to model real-world problems

==============================================================================
THEORY NOTES: OBJECT-ORIENTED PROGRAMMING
==============================================================================

OOP is a programming paradigm based on "objects" - bundles of data and behavior.

CORE CONCEPTS:

1. CLASS: A blueprint for creating objects
   - Defines attributes (data) and methods (behavior)
   - Like a cookie cutter that makes cookies

2. OBJECT/INSTANCE: A specific realization of a class
   - Created from the class blueprint
   - Has its own data but shares methods

3. ENCAPSULATION: Bundling data and methods together
   - Hide internal details
   - Expose clean interface

4. INHERITANCE: Creating new classes from existing ones
   - Child class inherits from parent class
   - Promotes code reuse

5. POLYMORPHISM: Different objects responding to same method
   - "Many forms" of the same operation
   - duck typing in Python

==============================================================================
THEORY NOTES: CLASSES IN PYTHON
==============================================================================

BASIC CLASS STRUCTURE:

    class ClassName:
        '''Docstring describing the class'''
        
        class_attribute = "shared by all instances"
        
        def __init__(self, param1, param2):
            '''Constructor - called when creating instance'''
            self.instance_attribute = param1
            self.another_attribute = param2
        
        def method(self):
            '''Instance method - operates on self'''
            return self.instance_attribute

SPECIAL METHODS (Dunder/Magic Methods):

    __init__(self, ...)  - Constructor
    __str__(self)        - String representation (for users)
    __repr__(self)       - Detailed representation (for developers)
    __eq__(self, other)  - Equality comparison (==)
    __lt__(self, other)  - Less than (<)
    __len__(self)        - Length (len())
    __add__(self, other) - Addition (+)

==============================================================================
WORKED EXAMPLES
==============================================================================
"""

from dataclasses import dataclass, field
from typing import List


# ===========================================================================
# Basic Class Example
# ===========================================================================

class Dog:
    """A simple Dog class demonstrating basic OOP concepts."""
    
    # Class attribute (shared by all instances)
    species = "Canis familiaris"
    
    def __init__(self, name: str, age: int, breed: str = "Unknown"):
        """
        Initialize a Dog instance.
        
        Args:
            name: The dog's name
            age: The dog's age in years
            breed: The dog's breed (optional)
        """
        # Instance attributes (unique to each instance)
        self.name = name
        self.age = age
        self.breed = breed
    
    def __str__(self) -> str:
        """User-friendly string representation."""
        return f"{self.name} ({self.breed}, {self.age} years old)"
    
    def __repr__(self) -> str:
        """Developer-friendly representation."""
        return f"Dog(name='{self.name}', age={self.age}, breed='{self.breed}')"
    
    def bark(self) -> str:
        """Make the dog bark."""
        return f"{self.name} says: Woof!"
    
    def birthday(self) -> None:
        """Increment the dog's age."""
        self.age += 1
        print(f"Happy birthday, {self.name}! Now {self.age} years old.")


def example_basic_class():
    """Demonstrates basic class usage."""
    print("=== Basic Class: Dog ===\n")
    
    # Create instances
    buddy = Dog("Buddy", 5, "Golden Retriever")
    max_dog = Dog("Max", 3, "German Shepherd")
    
    print(f"buddy: {buddy}")
    print(f"max_dog: {max_dog}")
    print()
    
    # Access attributes
    print(f"buddy.name = '{buddy.name}'")
    print(f"buddy.species = '{buddy.species}'")  # Class attribute
    print()
    
    # Call methods
    print(buddy.bark())
    print(max_dog.bark())
    print()
    
    # Modify state
    buddy.birthday()


# ===========================================================================
# Inheritance Example
# ===========================================================================

class Animal:
    """Base class for animals."""
    
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age
    
    def speak(self) -> str:
        """Override this in subclasses."""
        return "Some sound"
    
    def __str__(self) -> str:
        return f"{self.__class__.__name__}: {self.name}"


class Cat(Animal):
    """Cat class inheriting from Animal."""
    
    def __init__(self, name: str, age: int, indoor: bool = True):
        super().__init__(name, age)  # Call parent constructor
        self.indoor = indoor
    
    def speak(self) -> str:
        """Cats meow."""
        return f"{self.name} says: Meow!"
    
    def purr(self) -> str:
        """Cats can purr."""
        return f"{self.name} is purring..."


class Bird(Animal):
    """Bird class inheriting from Animal."""
    
    def __init__(self, name: str, age: int, can_fly: bool = True):
        super().__init__(name, age)
        self.can_fly = can_fly
    
    def speak(self) -> str:
        """Birds chirp."""
        return f"{self.name} says: Chirp chirp!"


def example_inheritance():
    """Demonstrates inheritance and polymorphism."""
    print("=== Inheritance and Polymorphism ===\n")
    
    # Create different animals
    cat = Cat("Whiskers", 4)
    bird = Bird("Tweety", 2)
    penguin = Bird("Pingu", 5, can_fly=False)
    
    # Polymorphism - same method, different behavior
    animals = [cat, bird, penguin]
    
    print("Polymorphism - calling speak() on different animals:")
    for animal in animals:
        print(f"  {animal}: {animal.speak()}")
    
    print(f"\nCat-specific method: {cat.purr()}")
    print(f"Penguin can fly? {penguin.can_fly}")


# ===========================================================================
# BankAccount Example (Encapsulation)
# ===========================================================================

class BankAccount:
    """
    A bank account demonstrating encapsulation.
    Uses property decorators for controlled access.
    """
    
    def __init__(self, owner: str, initial_balance: float = 0):
        self.owner = owner
        self._balance = initial_balance  # "Protected" by convention
        self._transaction_history = []
    
    @property
    def balance(self) -> float:
        """Read-only access to balance."""
        return self._balance
    
    def deposit(self, amount: float) -> bool:
        """Deposit money into the account."""
        if amount <= 0:
            print("Deposit amount must be positive")
            return False
        self._balance += amount
        self._transaction_history.append(f"Deposit: +${amount:.2f}")
        return True
    
    def withdraw(self, amount: float) -> bool:
        """Withdraw money from the account."""
        if amount <= 0:
            print("Withdrawal amount must be positive")
            return False
        if amount > self._balance:
            print("Insufficient funds")
            return False
        self._balance -= amount
        self._transaction_history.append(f"Withdrawal: -${amount:.2f}")
        return True
    
    def get_statement(self) -> str:
        """Get account statement."""
        lines = [f"Account Statement for {self.owner}"]
        lines.append("-" * 30)
        for transaction in self._transaction_history:
            lines.append(transaction)
        lines.append("-" * 30)
        lines.append(f"Current Balance: ${self._balance:.2f}")
        return "\n".join(lines)


def example_encapsulation():
    """Demonstrates encapsulation with BankAccount."""
    print("=== Encapsulation: BankAccount ===\n")
    
    account = BankAccount("Alice", 100)
    
    print(f"Initial balance: ${account.balance}")
    
    account.deposit(50)
    account.withdraw(30)
    account.withdraw(200)  # Should fail
    account.deposit(-10)   # Should fail
    
    print("\n" + account.get_statement())


# ===========================================================================
# Dataclasses (Python 3.7+)
# ===========================================================================

@dataclass
class Point:
    """A 2D point using dataclass."""
    x: float
    y: float
    
    def distance_from_origin(self) -> float:
        """Calculate distance from (0, 0)."""
        return (self.x ** 2 + self.y ** 2) ** 0.5


@dataclass
class Student:
    """A student record using dataclass with defaults."""
    name: str
    student_id: int
    gpa: float = 0.0
    courses: List[str] = field(default_factory=list)
    
    def add_course(self, course: str) -> None:
        """Add a course to the student's schedule."""
        self.courses.append(course)
    
    def __str__(self) -> str:
        return f"{self.name} (ID: {self.student_id}, GPA: {self.gpa:.2f})"


def example_dataclasses():
    """Demonstrates dataclasses."""
    print("=== Dataclasses ===\n")
    
    # Point dataclass
    p1 = Point(3, 4)
    p2 = Point(0, 0)
    
    print(f"Point 1: {p1}")
    print(f"Point 2: {p2}")
    print(f"Distance of p1 from origin: {p1.distance_from_origin()}")
    print(f"p1 == p2: {p1 == p2}")
    
    # Student dataclass
    print("\nStudent dataclass:")
    alice = Student("Alice", 12345, 3.8)
    alice.add_course("Python 101")
    alice.add_course("Data Structures")
    
    print(f"Student: {alice}")
    print(f"Courses: {alice.courses}")


# ===========================================================================
# Special Methods Example
# ===========================================================================

class Vector:
    """A 2D vector demonstrating special methods."""
    
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y
    
    def __str__(self) -> str:
        return f"Vector({self.x}, {self.y})"
    
    def __repr__(self) -> str:
        return f"Vector(x={self.x}, y={self.y})"
    
    def __add__(self, other: 'Vector') -> 'Vector':
        """Vector addition: v1 + v2"""
        return Vector(self.x + other.x, self.y + other.y)
    
    def __sub__(self, other: 'Vector') -> 'Vector':
        """Vector subtraction: v1 - v2"""
        return Vector(self.x - other.x, self.y - other.y)
    
    def __mul__(self, scalar: float) -> 'Vector':
        """Scalar multiplication: v * s"""
        return Vector(self.x * scalar, self.y * scalar)
    
    def __eq__(self, other: object) -> bool:
        """Equality: v1 == v2"""
        if not isinstance(other, Vector):
            return NotImplemented
        return self.x == other.x and self.y == other.y
    
    def magnitude(self) -> float:
        """Calculate the magnitude (length) of the vector."""
        return (self.x ** 2 + self.y ** 2) ** 0.5


def example_special_methods():
    """Demonstrates special methods."""
    print("=== Special Methods: Vector ===\n")
    
    v1 = Vector(3, 4)
    v2 = Vector(1, 2)
    
    print(f"v1 = {v1}")
    print(f"v2 = {v2}")
    print(f"v1 + v2 = {v1 + v2}")
    print(f"v1 - v2 = {v1 - v2}")
    print(f"v1 * 2 = {v1 * 2}")
    print(f"v1 == v2: {v1 == v2}")
    print(f"|v1| = {v1.magnitude()}")


"""
==============================================================================
PRACTICE PROBLEMS
==============================================================================
"""

def practice_1_rectangle():
    """
    EASY - Problem 1: Rectangle Class
    Create a Rectangle class with width, height attributes.
    Methods: area(), perimeter(), is_square()
    """
    pass


def practice_2_library():
    """
    MEDIUM - Problem 2: Library System
    Create Book and Library classes.
    Book: title, author, isbn, checked_out
    Library: add_book, checkout, return_book, search
    """
    pass


def practice_3_shapes_hierarchy():
    """
    HARD - Problem 3: Shape Hierarchy
    Create an abstract Shape class with:
    - Circle, Rectangle, Triangle subclasses
    - Each implements area() and perimeter()
    - Use polymorphism to calculate total area of shapes
    """
    pass


"""
==============================================================================
SOLUTIONS
==============================================================================
"""

def solution_1():
    class Rectangle:
        def __init__(self, width: float, height: float):
            self.width = width
            self.height = height
        
        def area(self) -> float:
            return self.width * self.height
        
        def perimeter(self) -> float:
            return 2 * (self.width + self.height)
        
        def is_square(self) -> bool:
            return self.width == self.height
        
        def __str__(self) -> str:
            return f"Rectangle({self.width}x{self.height})"
    
    rect = Rectangle(5, 3)
    square = Rectangle(4, 4)
    
    print(f"{rect}: area={rect.area()}, perimeter={rect.perimeter()}, square={rect.is_square()}")
    print(f"{square}: area={square.area()}, perimeter={square.perimeter()}, square={square.is_square()}")


def solution_2():
    @dataclass
    class Book:
        title: str
        author: str
        isbn: str
        checked_out: bool = False
    
    class Library:
        def __init__(self, name: str):
            self.name = name
            self.books: List[Book] = []
        
        def add_book(self, book: Book):
            self.books.append(book)
        
        def checkout(self, isbn: str) -> bool:
            for book in self.books:
                if book.isbn == isbn and not book.checked_out:
                    book.checked_out = True
                    return True
            return False
        
        def return_book(self, isbn: str) -> bool:
            for book in self.books:
                if book.isbn == isbn and book.checked_out:
                    book.checked_out = False
                    return True
            return False
        
        def search(self, query: str) -> List[Book]:
            return [b for b in self.books if query.lower() in b.title.lower()]
    
    lib = Library("City Library")
    lib.add_book(Book("Python 101", "John Doe", "123"))
    lib.add_book(Book("Data Science", "Jane Doe", "456"))
    
    print(f"Search 'Python': {lib.search('Python')}")
    print(f"Checkout 123: {lib.checkout('123')}")


def solution_3():
    import math
    
    class Shape:
        def area(self) -> float:
            raise NotImplementedError
        
        def perimeter(self) -> float:
            raise NotImplementedError
    
    class Circle(Shape):
        def __init__(self, radius: float):
            self.radius = radius
        
        def area(self) -> float:
            return math.pi * self.radius ** 2
        
        def perimeter(self) -> float:
            return 2 * math.pi * self.radius
    
    class Rectangle(Shape):
        def __init__(self, width: float, height: float):
            self.width = width
            self.height = height
        
        def area(self) -> float:
            return self.width * self.height
        
        def perimeter(self) -> float:
            return 2 * (self.width + self.height)
    
    shapes = [Circle(5), Rectangle(4, 6), Circle(3)]
    total = sum(s.area() for s in shapes)
    print(f"Total area of all shapes: {total:.2f}")


"""
==============================================================================
MINI-PROJECT: INVENTORY MANAGEMENT SYSTEM
==============================================================================
"""

def mini_project_inventory():
    """An inventory management system using OOP."""
    
    @dataclass
    class Product:
        name: str
        price: float
        quantity: int
        product_id: str
        
        def __str__(self):
            return f"{self.name} (${self.price:.2f}) - Stock: {self.quantity}"
    
    class Inventory:
        def __init__(self):
            self.products = {}
        
        def add_product(self, product: Product):
            self.products[product.product_id] = product
        
        def remove_product(self, product_id: str):
            if product_id in self.products:
                del self.products[product_id]
        
        def update_stock(self, product_id: str, quantity: int):
            if product_id in self.products:
                self.products[product_id].quantity += quantity
        
        def get_value(self) -> float:
            return sum(p.price * p.quantity for p in self.products.values())
    
    print("=" * 50)
    print("     INVENTORY MANAGEMENT SYSTEM")
    print("=" * 50)
    
    inv = Inventory()
    
    while True:
        print("\n1. Add product")
        print("2. View inventory")
        print("3. Update stock")
        print("4. Total value")
        print("5. Exit")
        
        choice = input("\nChoice: ").strip()
        
        if choice == "1":
            name = input("Product name: ")
            price = float(input("Price: "))
            qty = int(input("Quantity: "))
            pid = input("Product ID: ")
            inv.add_product(Product(name, price, qty, pid))
            print("Product added!")
            
        elif choice == "2":
            if inv.products:
                for p in inv.products.values():
                    print(f"  [{p.product_id}] {p}")
            else:
                print("No products.")
                
        elif choice == "3":
            pid = input("Product ID: ")
            qty = int(input("Quantity change (+/-): "))
            inv.update_stock(pid, qty)
            
        elif choice == "4":
            print(f"Total inventory value: ${inv.get_value():.2f}")
            
        elif choice == "5":
            print("Goodbye!")
            break


"""
==============================================================================
CHAPTER SUMMARY
==============================================================================

OOP Concepts:
- Class: Blueprint for objects
- Object: Instance of a class
- Encapsulation: Bundle data and behavior
- Inheritance: Extend existing classes
- Polymorphism: Same interface, different implementations

Python Class Syntax:
- __init__: Constructor
- self: Reference to current instance
- @property: Controlled attribute access
- super(): Call parent class methods

Special Methods:
- __str__, __repr__: String representations
- __add__, __sub__, etc.: Operator overloading
- __eq__, __lt__, etc.: Comparisons

Dataclasses:
- @dataclass decorator for cleaner data classes
- Auto-generates __init__, __repr__, __eq__
- Use field() for mutable defaults

==============================================================================
"""

if __name__ == "__main__":
    print("=" * 70)
    print("CHAPTER 10: OOP, CLASSES, AND DATACLASSES")
    print("=" * 70)
    print()
    
    example_basic_class()
    print()
    
    example_inheritance()
    print()
    
    example_encapsulation()
    print()
    
    example_dataclasses()
    print()
    
    example_special_methods()
    print()
    
    print("=" * 70)
    print("Solutions: solution_1(), solution_2(), solution_3()")
    print("Mini-project: mini_project_inventory()")
    print("=" * 70)
