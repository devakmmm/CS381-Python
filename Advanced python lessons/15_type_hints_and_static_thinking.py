"""
==============================================================================
CHAPTER 15: TYPE HINTS AND STATIC THINKING
==============================================================================

LEARNING OBJECTIVES:
By the end of this chapter, you will be able to:
1. Add type hints to functions and variables
2. Use the typing module for complex types
3. Understand static type checking with mypy
4. Apply type hints to improve code quality
5. Document code effectively with types
6. Use Optional, Union, and generics

==============================================================================
THEORY NOTES: TYPE HINTS
==============================================================================

TYPE HINTS (also called type annotations) are optional metadata about types.

Python is DYNAMICALLY typed (types checked at runtime).
Type hints enable STATIC type checking (types checked before running).

BASIC SYNTAX:
    
    # Variable annotations
    name: str = "Alice"
    age: int = 25
    pi: float = 3.14159
    
    # Function annotations
    def greet(name: str) -> str:
        return f"Hello, {name}!"
    
    # Parameter: name is str, return type: str

BENEFITS:
1. Documentation: Types are self-documenting
2. IDE support: Better autocomplete and error detection
3. Bug prevention: Catch errors before runtime
4. Maintainability: Easier to understand and refactor

==============================================================================
THEORY NOTES: THE TYPING MODULE
==============================================================================

The typing module provides complex type constructs:

COMMON TYPES:
    from typing import List, Dict, Set, Tuple, Optional, Union, Any
    
    List[int]           # List of integers
    Dict[str, int]      # Dict with str keys, int values
    Set[str]            # Set of strings
    Tuple[int, str]     # Tuple with exactly int, str
    Tuple[int, ...]     # Tuple of any number of ints
    
    Optional[str]       # str or None (same as Union[str, None])
    Union[int, str]     # int or str
    Any                 # Any type (avoid when possible)

CALLABLE:
    from typing import Callable
    
    # Function that takes int, returns str
    Callable[[int], str]
    
    # Function with no args, returns None
    Callable[[], None]

TYPE ALIASES:
    Vector = List[float]
    Matrix = List[Vector]
    
    def add_vectors(v1: Vector, v2: Vector) -> Vector:
        ...

GENERIC TYPES (Python 3.9+):
    # Modern syntax (3.9+)
    def process(items: list[int]) -> dict[str, int]:
        ...
    
    # Older syntax (3.7-3.8)
    from typing import List, Dict
    def process(items: List[int]) -> Dict[str, int]:
        ...

==============================================================================
WORKED EXAMPLES
==============================================================================
"""

from typing import (
    List, Dict, Set, Tuple, Optional, Union, Any,
    Callable, TypeVar, Generic, Iterable
)
from dataclasses import dataclass


# ===========================================================================
# Basic Type Hints
# ===========================================================================

def example_basic_hints():
    """Demonstrates basic type hints."""
    print("=== Basic Type Hints ===\n")
    
    # Variable annotations
    name: str = "Alice"
    age: int = 25
    height: float = 5.7
    is_student: bool = True
    
    print("Variable annotations:")
    print(f"  name: str = {name}")
    print(f"  age: int = {age}")
    print(f"  height: float = {height}")
    print(f"  is_student: bool = {is_student}")


def greet(name: str) -> str:
    """Greet a person by name."""
    return f"Hello, {name}!"


def add(a: int, b: int) -> int:
    """Add two integers."""
    return a + b


def process_items(items: List[str]) -> Dict[str, int]:
    """Count the length of each item."""
    return {item: len(item) for item in items}


def example_function_hints():
    """Demonstrates function type hints."""
    print("=== Function Type Hints ===\n")
    
    print(f"greet('Alice'): {greet('Alice')}")
    print(f"add(3, 5): {add(3, 5)}")
    print(f"process_items(['cat', 'dog']): {process_items(['cat', 'dog'])}")


# ===========================================================================
# Optional and Union
# ===========================================================================

def find_user(user_id: int) -> Optional[Dict[str, Any]]:
    """Find a user by ID. Returns None if not found."""
    users = {1: {"name": "Alice", "age": 25}}
    return users.get(user_id)


def process_input(value: Union[int, str]) -> str:
    """Process either an integer or string input."""
    if isinstance(value, int):
        return f"Integer: {value}"
    return f"String: {value}"


def example_optional_union():
    """Demonstrates Optional and Union types."""
    print("=== Optional and Union ===\n")
    
    print("Optional[Dict] - may return None:")
    user = find_user(1)
    print(f"  find_user(1): {user}")
    user = find_user(999)
    print(f"  find_user(999): {user}")
    
    print("\nUnion[int, str] - accepts either type:")
    print(f"  process_input(42): {process_input(42)}")
    print(f"  process_input('hello'): {process_input('hello')}")


# ===========================================================================
# Complex Types
# ===========================================================================

# Type aliases for readability
Coordinates = Tuple[float, float]
Path = List[Coordinates]
Grid = Dict[Coordinates, str]


def calculate_distance(p1: Coordinates, p2: Coordinates) -> float:
    """Calculate Euclidean distance between two points."""
    return ((p2[0] - p1[0])**2 + (p2[1] - p1[1])**2) ** 0.5


def path_length(path: Path) -> float:
    """Calculate total length of a path."""
    total = 0.0
    for i in range(len(path) - 1):
        total += calculate_distance(path[i], path[i + 1])
    return total


def example_complex_types():
    """Demonstrates complex type annotations."""
    print("=== Complex Types ===\n")
    
    p1: Coordinates = (0, 0)
    p2: Coordinates = (3, 4)
    
    print(f"Distance from {p1} to {p2}: {calculate_distance(p1, p2)}")
    
    path: Path = [(0, 0), (1, 1), (2, 2), (3, 3)]
    print(f"Path length of {path}: {path_length(path):.2f}")


# ===========================================================================
# Callable Types
# ===========================================================================

def apply_operation(
    x: int,
    y: int,
    operation: Callable[[int, int], int]
) -> int:
    """Apply an operation to two numbers."""
    return operation(x, y)


def example_callable():
    """Demonstrates Callable type hints."""
    print("=== Callable Types ===\n")
    
    def multiply(a: int, b: int) -> int:
        return a * b
    
    result = apply_operation(5, 3, multiply)
    print(f"apply_operation(5, 3, multiply): {result}")
    
    # Using lambda
    result = apply_operation(10, 3, lambda a, b: a - b)
    print(f"apply_operation(10, 3, subtract_lambda): {result}")


# ===========================================================================
# Generic Types
# ===========================================================================

T = TypeVar('T')


def first_element(items: List[T]) -> Optional[T]:
    """Return the first element of a list, or None if empty."""
    return items[0] if items else None


def example_generics():
    """Demonstrates generic types."""
    print("=== Generic Types ===\n")
    
    # Works with any type
    print(f"first_element([1, 2, 3]): {first_element([1, 2, 3])}")
    print(f"first_element(['a', 'b']): {first_element(['a', 'b'])}")
    print(f"first_element([]): {first_element([])}")


# ===========================================================================
# Typed Dataclasses
# ===========================================================================

@dataclass
class Person:
    """A person with typed attributes."""
    name: str
    age: int
    email: Optional[str] = None
    tags: List[str] = None
    
    def __post_init__(self):
        if self.tags is None:
            self.tags = []
    
    def add_tag(self, tag: str) -> None:
        self.tags.append(tag)
    
    def is_adult(self) -> bool:
        return self.age >= 18


def example_typed_dataclass():
    """Demonstrates typed dataclasses."""
    print("=== Typed Dataclasses ===\n")
    
    alice = Person("Alice", 25, "alice@example.com")
    alice.add_tag("developer")
    
    print(f"Person: {alice}")
    print(f"Is adult? {alice.is_adult()}")
    print(f"Tags: {alice.tags}")


"""
==============================================================================
PRACTICE PROBLEMS
==============================================================================
"""

def practice_1_add_hints():
    """
    EASY - Problem 1: Add Type Hints
    Add appropriate type hints to these functions.
    """
    def calculate_average(numbers):
        return sum(numbers) / len(numbers)
    
    def find_longest(words):
        return max(words, key=len)
    
    def merge_dicts(d1, d2):
        result = d1.copy()
        result.update(d2)
        return result


def practice_2_typed_class():
    """
    MEDIUM - Problem 2: Typed Class
    Create a fully typed class for a ShoppingCart with:
    - items: list of (name, price, quantity) tuples
    - add_item, remove_item, total methods
    """
    pass


def practice_3_generic_function():
    """
    HARD - Problem 3: Generic Function
    Create a generic function 'find_by_key' that searches
    a list of dicts for items matching a key-value pair.
    """
    pass


"""
==============================================================================
SOLUTIONS
==============================================================================
"""

def solution_1():
    from typing import List, Dict
    
    def calculate_average(numbers: List[float]) -> float:
        return sum(numbers) / len(numbers)
    
    def find_longest(words: List[str]) -> str:
        return max(words, key=len)
    
    def merge_dicts(d1: Dict[str, Any], d2: Dict[str, Any]) -> Dict[str, Any]:
        result = d1.copy()
        result.update(d2)
        return result
    
    print("Type-hinted functions:")
    print(f"  calculate_average([1, 2, 3]): {calculate_average([1, 2, 3])}")
    print(f"  find_longest(['cat', 'elephant']): {find_longest(['cat', 'elephant'])}")
    print(f"  merge_dicts({{'a': 1}}, {{'b': 2}}): {merge_dicts({'a': 1}, {'b': 2})}")


def solution_2():
    Item = Tuple[str, float, int]  # name, price, quantity
    
    @dataclass
    class ShoppingCart:
        items: List[Item] = None
        
        def __post_init__(self):
            if self.items is None:
                self.items = []
        
        def add_item(self, name: str, price: float, quantity: int = 1) -> None:
            self.items.append((name, price, quantity))
        
        def remove_item(self, name: str) -> bool:
            for i, (n, _, _) in enumerate(self.items):
                if n == name:
                    self.items.pop(i)
                    return True
            return False
        
        def total(self) -> float:
            return sum(price * qty for _, price, qty in self.items)
    
    cart = ShoppingCart()
    cart.add_item("Apple", 0.50, 3)
    cart.add_item("Bread", 2.00, 1)
    print(f"Cart total: ${cart.total():.2f}")


def solution_3():
    T = TypeVar('T', bound=Dict)
    
    def find_by_key(
        items: List[T],
        key: str,
        value: Any
    ) -> List[T]:
        """Find all dicts where key matches value."""
        return [item for item in items if item.get(key) == value]
    
    users = [
        {"name": "Alice", "role": "admin"},
        {"name": "Bob", "role": "user"},
        {"name": "Charlie", "role": "admin"}
    ]
    
    admins = find_by_key(users, "role", "admin")
    print(f"Admins: {admins}")


"""
==============================================================================
MINI-PROJECT: TYPE-SAFE API CLIENT
==============================================================================
"""

def mini_project_api_client():
    """A type-safe API client demonstration."""
    print("=" * 50)
    print("     TYPE-SAFE API CLIENT")
    print("=" * 50)
    
    @dataclass
    class APIResponse:
        status: int
        data: Optional[Dict[str, Any]]
        error: Optional[str]
        
        @property
        def ok(self) -> bool:
            return 200 <= self.status < 300
    
    class APIClient:
        def __init__(self, base_url: str):
            self.base_url: str = base_url
            self._cache: Dict[str, APIResponse] = {}
        
        def get(self, endpoint: str) -> APIResponse:
            """Simulate GET request."""
            # Simulated responses
            if endpoint == "/users":
                return APIResponse(200, [{"id": 1, "name": "Alice"}], None)
            elif endpoint == "/error":
                return APIResponse(500, None, "Internal error")
            else:
                return APIResponse(404, None, "Not found")
        
        def post(self, endpoint: str, data: Dict[str, Any]) -> APIResponse:
            """Simulate POST request."""
            return APIResponse(201, {"created": True, **data}, None)
    
    # Usage
    client = APIClient("https://api.example.com")
    
    response = client.get("/users")
    print(f"\nGET /users:")
    print(f"  Status: {response.status}")
    print(f"  OK: {response.ok}")
    print(f"  Data: {response.data}")
    
    response = client.get("/error")
    print(f"\nGET /error:")
    print(f"  Status: {response.status}")
    print(f"  Error: {response.error}")


"""
==============================================================================
CHAPTER SUMMARY
==============================================================================

Basic Type Hints:
- Variables: name: str = "Alice"
- Functions: def greet(name: str) -> str:

Complex Types (from typing):
- List[T], Dict[K, V], Set[T], Tuple[T, ...]
- Optional[T] = Union[T, None]
- Union[T1, T2] for multiple types
- Callable[[Args], Return] for functions

Generic Types:
- TypeVar for generic functions
- Generic[T] for generic classes

Benefits:
- Better documentation
- IDE support and autocomplete
- Static analysis with mypy
- Easier maintenance

Type Checking:
- mypy filename.py
- python -m mypy filename.py

==============================================================================
"""

if __name__ == "__main__":
    print("=" * 70)
    print("CHAPTER 15: TYPE HINTS AND STATIC THINKING")
    print("=" * 70)
    print()
    
    example_basic_hints()
    print()
    
    example_function_hints()
    print()
    
    example_optional_union()
    print()
    
    example_complex_types()
    print()
    
    example_callable()
    print()
    
    example_generics()
    print()
    
    example_typed_dataclass()
    print()
    
    print("=" * 70)
    print("Solutions: solution_1(), solution_2(), solution_3()")
    print("Mini-project: mini_project_api_client()")
    print("=" * 70)
