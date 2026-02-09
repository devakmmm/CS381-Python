"""
==============================================================================
CHAPTER 16: CAPSTONE PROJECT - COMPREHENSIVE APPLICATION
==============================================================================

This capstone project integrates concepts from ALL previous chapters into a
complete, production-quality application.

PROJECT: PERSONAL EXPENSE TRACKER

This application demonstrates:
- Object-Oriented Programming (Classes, Inheritance, Dataclasses)
- File I/O (JSON persistence)
- Exception Handling
- Type Hints
- Testing
- Command-Line Interface
- Data Structures (Lists, Dicts, Sets)
- Functions and Decomposition
- String Formatting
- Control Flow
- Generators and Comprehensions

==============================================================================
"""

from dataclasses import dataclass, field
from datetime import datetime, date
from typing import List, Dict, Optional, Tuple
from enum import Enum
import json
import os
from collections import defaultdict


# ==============================================================================
# ENUMERATIONS
# ==============================================================================

class Category(Enum):
    """Expense categories."""
    FOOD = "food"
    TRANSPORT = "transport"
    ENTERTAINMENT = "entertainment"
    UTILITIES = "utilities"
    SHOPPING = "shopping"
    HEALTH = "health"
    OTHER = "other"
    
    @classmethod
    def from_string(cls, s: str) -> 'Category':
        """Convert string to Category, defaulting to OTHER."""
        s = s.lower()
        for cat in cls:
            if cat.value == s:
                return cat
        return cls.OTHER


# ==============================================================================
# DATA MODELS
# ==============================================================================

@dataclass
class Expense:
    """Represents a single expense entry."""
    amount: float
    category: Category
    description: str
    date: date
    expense_id: Optional[int] = None
    
    def to_dict(self) -> Dict:
        """Convert expense to dictionary for JSON serialization."""
        return {
            "id": self.expense_id,
            "amount": self.amount,
            "category": self.category.value,
            "description": self.description,
            "date": self.date.isoformat()
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Expense':
        """Create Expense from dictionary."""
        return cls(
            expense_id=data.get("id"),
            amount=data["amount"],
            category=Category.from_string(data["category"]),
            description=data["description"],
            date=date.fromisoformat(data["date"])
        )
    
    def __str__(self) -> str:
        return (f"[{self.expense_id:04d}] {self.date} | "
                f"${self.amount:8.2f} | {self.category.value:12} | "
                f"{self.description}")


@dataclass
class Budget:
    """Monthly budget for a category."""
    category: Category
    limit: float
    
    def to_dict(self) -> Dict:
        return {"category": self.category.value, "limit": self.limit}
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Budget':
        return cls(
            category=Category.from_string(data["category"]),
            limit=data["limit"]
        )


# ==============================================================================
# DATA STORAGE
# ==============================================================================

class ExpenseStorage:
    """Handles persistence of expense data."""
    
    def __init__(self, filepath: str = "expenses.json"):
        self.filepath = filepath
        self._next_id = 1
        self._expenses: List[Expense] = []
        self._budgets: Dict[Category, Budget] = {}
        self._load()
    
    def _load(self) -> None:
        """Load data from file."""
        if os.path.exists(self.filepath):
            try:
                with open(self.filepath, 'r') as f:
                    data = json.load(f)
                
                self._expenses = [Expense.from_dict(e) for e in data.get("expenses", [])]
                self._budgets = {
                    Category.from_string(b["category"]): Budget.from_dict(b)
                    for b in data.get("budgets", [])
                }
                self._next_id = data.get("next_id", 1)
            except (json.JSONDecodeError, KeyError) as e:
                print(f"Warning: Could not load data: {e}")
                self._expenses = []
                self._budgets = {}
    
    def _save(self) -> None:
        """Save data to file."""
        data = {
            "expenses": [e.to_dict() for e in self._expenses],
            "budgets": [b.to_dict() for b in self._budgets.values()],
            "next_id": self._next_id
        }
        with open(self.filepath, 'w') as f:
            json.dump(data, f, indent=2)
    
    def add_expense(self, expense: Expense) -> int:
        """Add an expense and return its ID."""
        expense.expense_id = self._next_id
        self._next_id += 1
        self._expenses.append(expense)
        self._save()
        return expense.expense_id
    
    def delete_expense(self, expense_id: int) -> bool:
        """Delete an expense by ID."""
        for i, e in enumerate(self._expenses):
            if e.expense_id == expense_id:
                self._expenses.pop(i)
                self._save()
                return True
        return False
    
    def get_all_expenses(self) -> List[Expense]:
        """Get all expenses."""
        return self._expenses.copy()
    
    def get_expenses_by_category(self, category: Category) -> List[Expense]:
        """Get expenses filtered by category."""
        return [e for e in self._expenses if e.category == category]
    
    def get_expenses_by_date_range(
        self, start: date, end: date
    ) -> List[Expense]:
        """Get expenses within a date range."""
        return [e for e in self._expenses if start <= e.date <= end]
    
    def set_budget(self, budget: Budget) -> None:
        """Set or update a budget."""
        self._budgets[budget.category] = budget
        self._save()
    
    def get_budget(self, category: Category) -> Optional[Budget]:
        """Get budget for a category."""
        return self._budgets.get(category)
    
    def get_all_budgets(self) -> Dict[Category, Budget]:
        """Get all budgets."""
        return self._budgets.copy()


# ==============================================================================
# ANALYTICS
# ==============================================================================

class ExpenseAnalytics:
    """Provides analytics on expense data."""
    
    def __init__(self, storage: ExpenseStorage):
        self.storage = storage
    
    def total_spending(
        self,
        start: Optional[date] = None,
        end: Optional[date] = None
    ) -> float:
        """Calculate total spending in a date range."""
        expenses = self.storage.get_all_expenses()
        if start and end:
            expenses = [e for e in expenses if start <= e.date <= end]
        return sum(e.amount for e in expenses)
    
    def spending_by_category(self) -> Dict[Category, float]:
        """Get spending breakdown by category."""
        result = defaultdict(float)
        for expense in self.storage.get_all_expenses():
            result[expense.category] += expense.amount
        return dict(result)
    
    def monthly_summary(self, year: int, month: int) -> Dict:
        """Get summary for a specific month."""
        expenses = self.storage.get_all_expenses()
        monthly = [
            e for e in expenses
            if e.date.year == year and e.date.month == month
        ]
        
        by_category = defaultdict(float)
        for e in monthly:
            by_category[e.category] += e.amount
        
        return {
            "total": sum(e.amount for e in monthly),
            "count": len(monthly),
            "average": sum(e.amount for e in monthly) / len(monthly) if monthly else 0,
            "by_category": dict(by_category)
        }
    
    def budget_status(self) -> List[Dict]:
        """Check budget status for all categories."""
        budgets = self.storage.get_all_budgets()
        spending = self.spending_by_category()
        
        today = date.today()
        monthly_expenses = self.storage.get_expenses_by_date_range(
            date(today.year, today.month, 1),
            today
        )
        monthly_by_cat = defaultdict(float)
        for e in monthly_expenses:
            monthly_by_cat[e.category] += e.amount
        
        status = []
        for category, budget in budgets.items():
            spent = monthly_by_cat.get(category, 0)
            status.append({
                "category": category.value,
                "budget": budget.limit,
                "spent": spent,
                "remaining": budget.limit - spent,
                "percentage": (spent / budget.limit * 100) if budget.limit > 0 else 0
            })
        
        return status
    
    def top_expenses(self, n: int = 5) -> List[Expense]:
        """Get the top N largest expenses."""
        expenses = self.storage.get_all_expenses()
        return sorted(expenses, key=lambda e: e.amount, reverse=True)[:n]


# ==============================================================================
# USER INTERFACE
# ==============================================================================

class ExpenseTrackerCLI:
    """Command-line interface for the expense tracker."""
    
    def __init__(self, storage_file: str = "expenses.json"):
        self.storage = ExpenseStorage(storage_file)
        self.analytics = ExpenseAnalytics(self.storage)
    
    def run(self) -> None:
        """Main application loop."""
        self._print_header()
        
        while True:
            self._print_menu()
            choice = input("\nEnter choice: ").strip()
            
            try:
                if choice == "1":
                    self._add_expense()
                elif choice == "2":
                    self._view_expenses()
                elif choice == "3":
                    self._delete_expense()
                elif choice == "4":
                    self._view_summary()
                elif choice == "5":
                    self._manage_budgets()
                elif choice == "6":
                    self._check_budget_status()
                elif choice == "7":
                    self._view_analytics()
                elif choice == "8":
                    print("\nThank you for using Expense Tracker. Goodbye!")
                    break
                else:
                    print("\nInvalid choice. Please try again.")
            except Exception as e:
                print(f"\nError: {e}")
    
    def _print_header(self) -> None:
        print("\n" + "=" * 60)
        print("         PERSONAL EXPENSE TRACKER")
        print("         A Capstone Project")
        print("=" * 60)
    
    def _print_menu(self) -> None:
        print("\n--- MAIN MENU ---")
        print("1. Add expense")
        print("2. View expenses")
        print("3. Delete expense")
        print("4. View summary")
        print("5. Manage budgets")
        print("6. Check budget status")
        print("7. View analytics")
        print("8. Exit")
    
    def _add_expense(self) -> None:
        print("\n--- ADD EXPENSE ---")
        
        # Get amount
        while True:
            try:
                amount = float(input("Amount: $"))
                if amount <= 0:
                    print("Amount must be positive.")
                    continue
                break
            except ValueError:
                print("Invalid amount. Please enter a number.")
        
        # Get category
        print("\nCategories:")
        for i, cat in enumerate(Category, 1):
            print(f"  {i}. {cat.value}")
        
        while True:
            try:
                cat_num = int(input("Category number: "))
                category = list(Category)[cat_num - 1]
                break
            except (ValueError, IndexError):
                print("Invalid category. Please try again.")
        
        # Get description
        description = input("Description: ").strip()
        if not description:
            description = "No description"
        
        # Get date
        date_str = input("Date (YYYY-MM-DD, or press Enter for today): ").strip()
        if date_str:
            try:
                expense_date = date.fromisoformat(date_str)
            except ValueError:
                print("Invalid date format. Using today's date.")
                expense_date = date.today()
        else:
            expense_date = date.today()
        
        # Create and save expense
        expense = Expense(
            amount=amount,
            category=category,
            description=description,
            date=expense_date
        )
        
        expense_id = self.storage.add_expense(expense)
        print(f"\n✓ Expense added with ID: {expense_id}")
    
    def _view_expenses(self) -> None:
        print("\n--- VIEW EXPENSES ---")
        
        expenses = self.storage.get_all_expenses()
        
        if not expenses:
            print("No expenses recorded.")
            return
        
        # Sort by date (newest first)
        expenses.sort(key=lambda e: e.date, reverse=True)
        
        print(f"\n{'ID':6} {'Date':12} {'Amount':>10} {'Category':12} Description")
        print("-" * 60)
        
        for expense in expenses[:20]:  # Show last 20
            print(expense)
        
        if len(expenses) > 20:
            print(f"\n... and {len(expenses) - 20} more expenses")
        
        total = sum(e.amount for e in expenses)
        print("-" * 60)
        print(f"{'Total:':6} {'':<12} ${total:>9.2f}")
    
    def _delete_expense(self) -> None:
        print("\n--- DELETE EXPENSE ---")
        
        try:
            expense_id = int(input("Enter expense ID to delete: "))
            if self.storage.delete_expense(expense_id):
                print(f"✓ Expense {expense_id} deleted.")
            else:
                print(f"Expense {expense_id} not found.")
        except ValueError:
            print("Invalid ID.")
    
    def _view_summary(self) -> None:
        print("\n--- EXPENSE SUMMARY ---")
        
        today = date.today()
        summary = self.analytics.monthly_summary(today.year, today.month)
        
        print(f"\nSummary for {today.strftime('%B %Y')}:")
        print(f"  Total expenses: {summary['count']}")
        print(f"  Total spent: ${summary['total']:.2f}")
        print(f"  Average expense: ${summary['average']:.2f}")
        
        print("\n  By Category:")
        for cat, amount in summary['by_category'].items():
            print(f"    {cat.value:12}: ${amount:>8.2f}")
    
    def _manage_budgets(self) -> None:
        print("\n--- MANAGE BUDGETS ---")
        
        print("\nCategories:")
        for i, cat in enumerate(Category, 1):
            budget = self.storage.get_budget(cat)
            limit_str = f"${budget.limit:.2f}" if budget else "Not set"
            print(f"  {i}. {cat.value:12} - Budget: {limit_str}")
        
        try:
            cat_num = int(input("\nCategory number to set budget: "))
            category = list(Category)[cat_num - 1]
            
            limit = float(input(f"Monthly budget for {category.value}: $"))
            
            self.storage.set_budget(Budget(category, limit))
            print(f"✓ Budget set: ${limit:.2f}/month for {category.value}")
        except (ValueError, IndexError):
            print("Invalid input.")
    
    def _check_budget_status(self) -> None:
        print("\n--- BUDGET STATUS ---")
        
        status = self.analytics.budget_status()
        
        if not status:
            print("No budgets set.")
            return
        
        print(f"\n{'Category':12} {'Budget':>10} {'Spent':>10} {'Remaining':>10} Status")
        print("-" * 60)
        
        for s in status:
            if s['percentage'] >= 100:
                indicator = "🔴 OVER"
            elif s['percentage'] >= 80:
                indicator = "🟡 WARNING"
            else:
                indicator = "🟢 OK"
            
            print(f"{s['category']:12} ${s['budget']:>9.2f} ${s['spent']:>9.2f} "
                  f"${s['remaining']:>9.2f} {indicator}")
    
    def _view_analytics(self) -> None:
        print("\n--- ANALYTICS ---")
        
        print("\nTop 5 largest expenses:")
        for i, expense in enumerate(self.analytics.top_expenses(5), 1):
            print(f"  {i}. ${expense.amount:.2f} - {expense.category.value} "
                  f"({expense.date})")
        
        print("\nAll-time spending by category:")
        by_cat = self.analytics.spending_by_category()
        for cat, amount in sorted(by_cat.items(), key=lambda x: x[1], reverse=True):
            print(f"  {cat.value:12}: ${amount:>10.2f}")
        
        print(f"\nTotal all-time spending: ${self.analytics.total_spending():,.2f}")


# ==============================================================================
# UNIT TESTS
# ==============================================================================

def run_tests():
    """Run unit tests for the expense tracker."""
    import unittest
    
    class TestExpense(unittest.TestCase):
        def test_expense_creation(self):
            e = Expense(50.0, Category.FOOD, "Groceries", date(2024, 1, 15))
            self.assertEqual(e.amount, 50.0)
            self.assertEqual(e.category, Category.FOOD)
        
        def test_expense_to_dict(self):
            e = Expense(50.0, Category.FOOD, "Test", date(2024, 1, 15), expense_id=1)
            d = e.to_dict()
            self.assertEqual(d["amount"], 50.0)
            self.assertEqual(d["category"], "food")
        
        def test_expense_from_dict(self):
            d = {"id": 1, "amount": 50.0, "category": "food",
                 "description": "Test", "date": "2024-01-15"}
            e = Expense.from_dict(d)
            self.assertEqual(e.amount, 50.0)
    
    class TestCategory(unittest.TestCase):
        def test_from_string(self):
            self.assertEqual(Category.from_string("food"), Category.FOOD)
            self.assertEqual(Category.from_string("FOOD"), Category.FOOD)
            self.assertEqual(Category.from_string("invalid"), Category.OTHER)
    
    # Run tests
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    suite.addTests(loader.loadTestsFromTestCase(TestExpense))
    suite.addTests(loader.loadTestsFromTestCase(TestCategory))
    
    print("\n" + "=" * 60)
    print("RUNNING UNIT TESTS")
    print("=" * 60 + "\n")
    
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(suite)


# ==============================================================================
# DEMONSTRATION
# ==============================================================================

def demo():
    """Demonstrate the expense tracker with sample data."""
    print("\n" + "=" * 60)
    print("EXPENSE TRACKER DEMO")
    print("=" * 60)
    
    # Use a temporary file for demo
    storage = ExpenseStorage("demo_expenses.json")
    analytics = ExpenseAnalytics(storage)
    
    # Add sample expenses
    sample_expenses = [
        Expense(45.50, Category.FOOD, "Groceries", date.today()),
        Expense(25.00, Category.TRANSPORT, "Gas", date.today()),
        Expense(120.00, Category.UTILITIES, "Electric bill", date.today()),
        Expense(15.99, Category.ENTERTAINMENT, "Movie", date.today()),
        Expense(89.99, Category.SHOPPING, "Clothes", date.today()),
    ]
    
    print("\nAdding sample expenses...")
    for expense in sample_expenses:
        expense_id = storage.add_expense(expense)
        print(f"  Added: {expense.description} (${expense.amount:.2f}) - ID: {expense_id}")
    
    # Set budgets
    print("\nSetting budgets...")
    storage.set_budget(Budget(Category.FOOD, 200.0))
    storage.set_budget(Budget(Category.ENTERTAINMENT, 50.0))
    print("  Food: $200/month")
    print("  Entertainment: $50/month")
    
    # Show analytics
    print("\n--- Analytics ---")
    print(f"Total spending: ${analytics.total_spending():.2f}")
    
    print("\nSpending by category:")
    for cat, amount in analytics.spending_by_category().items():
        print(f"  {cat.value}: ${amount:.2f}")
    
    print("\nBudget status:")
    for status in analytics.budget_status():
        print(f"  {status['category']}: ${status['spent']:.2f} / ${status['budget']:.2f} "
              f"({status['percentage']:.1f}%)")
    
    # Cleanup demo file
    if os.path.exists("demo_expenses.json"):
        os.remove("demo_expenses.json")
    
    print("\n" + "=" * 60)
    print("DEMO COMPLETE")
    print("=" * 60)


# ==============================================================================
# MAIN ENTRY POINT
# ==============================================================================

def main():
    """Main entry point for the application."""
    import sys
    
    if len(sys.argv) > 1:
        if sys.argv[1] == "--test":
            run_tests()
        elif sys.argv[1] == "--demo":
            demo()
        elif sys.argv[1] == "--help":
            print("Usage: python 16_capstone_project.py [--test|--demo|--help]")
            print("  --test   Run unit tests")
            print("  --demo   Run demonstration")
            print("  --help   Show this help")
            print("  (no args) Run interactive application")
    else:
        # Run interactive CLI
        cli = ExpenseTrackerCLI()
        cli.run()


"""
==============================================================================
CHAPTER SUMMARY
==============================================================================

This capstone project demonstrates:

1. PROJECT STRUCTURE
   - Separation of concerns (data models, storage, analytics, UI)
   - Type hints throughout
   - Docstrings and documentation

2. DATA MODELING
   - Dataclasses for structured data
   - Enums for categories
   - Serialization (to_dict/from_dict)

3. PERSISTENCE
   - JSON file storage
   - CRUD operations
   - Error handling for file operations

4. ANALYTICS
   - Data aggregation and filtering
   - Statistical calculations
   - Generator expressions for efficiency

5. USER INTERFACE
   - Command-line interface
   - Input validation
   - Clear feedback and formatting

6. TESTING
   - Unit tests with unittest
   - Test isolation

7. BEST PRACTICES
   - Single Responsibility Principle
   - Clean code organization
   - Meaningful names and comments

==============================================================================
"""

if __name__ == "__main__":
    main()
