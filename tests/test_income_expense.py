import unittest
from datetime import date

from models.budget_planner import BudgetPlanner
from models.expense_category import ExpenseCategoryNode
from models.expense import Expense, ExpenseType
from models.income_entry import IncomeEntry

class TestIncomeAndExpense(unittest.TestCase):
    def test_create_valid_income_entry(self): # verify that an IncomeEntry stores the amount, date, and source correctly
        entry = IncomeEntry(2500.0, date(2026, 11, 27), "Paycheck")
        self.assertEqual(entry.amount, 2500.0)
        self.assertEqual(entry.date, date(2026, 11, 27))
        self.assertEqual(entry.source, "Paycheck")

    def test_invalid_income_entry(self): # verify that an entry with incorrect data types raises the expected errors
        with self.assertRaises(ValueError):
            IncomeEntry(0.0, date(2026, 11, 27), "Paycheck") # tests Zero and Negative amounts for income entry
        with self.assertRaises(ValueError):
            IncomeEntry(-100.0, date(2026, 11, 27), "Paycheck")
        with self.assertRaises(TypeError):
            IncomeEntry(1000.0, "2026 11 27", "Paycheck") # tests date entry using string instead of datetime.date object
    def test_create_expense_and_validation(self):  # verify Expense stores attributes, links categories, and validates inputs
        rent_category = ExpenseCategoryNode("Rent")
        expense = Expense(
            expense_amount=1200.0,
            expense_date=date(2026, 11, 27),
            description="November rent",
            expense_type=ExpenseType.ESSENTIAL,
            category=rent_category,
        )
        self.assertEqual(expense.amount, 1200.0)
        self.assertEqual(expense.expense_type, ExpenseType.ESSENTIAL)
        self.assertEqual(expense.category.name, "Rent")

        with self.assertRaises(TypeError):
            Expense(50.0, date(2026, 11, 27), "Groceries", "Essential")  # string instead of ExpenseType enum
        with self.assertRaises(ValueError):
            Expense(-25.0, date(2026, 11, 27), "Refund", ExpenseType.DISCRETIONARY)  # negative expense amount

    def test_budget_planner_totals(self):  # verify BudgetPlanner adds entries and calculates totals accurately
        planner = BudgetPlanner()
        planner.add_income(IncomeEntry(3000.0, date(2026, 11, 1), "Salary"))
        planner.add_income(IncomeEntry(500.0, date(2026, 11, 15), "Freelance"))

        planner.add_expense(Expense(1000.0, date(2026, 11, 3), "Rent", ExpenseType.ESSENTIAL))
        planner.add_expense(Expense(250.0, date(2026, 11, 10), "Concert", ExpenseType.DISCRETIONARY))

        self.assertEqual(planner.calculate_total_income(), 3500.0)
        self.assertEqual(planner.calculate_total_expenses(), 1250.0)
        self.assertEqual(planner.calculate_expenses_by_type(ExpenseType.ESSENTIAL), 1000.0)
        self.assertEqual(planner.calculate_expenses_by_type(ExpenseType.DISCRETIONARY), 250.0)
        self.assertEqual(planner.calculate_available_funds(), 2250.0)


if __name__ == "__main__":
    unittest.main()

    
