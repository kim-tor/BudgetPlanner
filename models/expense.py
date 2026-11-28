from enum import Enum
from datetime import date
from models.expense_category import ExpenseCategoryNode

class ExpenseType(Enum):
    ESSENTIAL = "Essential" # Necessary expenses (rent, food, transportation)
    DISCRETIONARY = "Discretionary" # Optional expenses (dining out, entertainment)

class Expense: # Class represents a single individual expense entry, and its values/characteristics
    def __init__(self, expense_amount: float, expense_date: date, description: str, expense_type: ExpenseType, category: ExpenseCategoryNode | None = None):
        if expense_amount <= 0: # validate expense value is more than $0
            raise ValueError("Expense amount must be greater than $0.")
        if not isinstance(expense_date, date): # validate expense_date is a proper object
            raise TypeError("Expense entry must be a datetime.date object.")
        if not isinstance(expense_type, ExpenseType): # validate expense_type is a valid ExpenseType member
            raise TypeError("Expense type must be an ExpenseType enum value. (Essential or Discretionary)")
        if category is not None and not isinstance(category, ExpenseCategoryNode): # validate expense category is a valid ExpenseCategoryNode type
            raise TypeError("Category must be an ExpenseCategoryNode (or None).")
        self.amount = float(expense_amount)
        self.date = expense_date
        self.description = description
        self.expense_type = expense_type
        self.category = category

    