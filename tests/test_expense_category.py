import unittest
from models.expense_category import ExpenseCategoryNode, create_default_category_tree
from datetime import date
from models.budget_planner import BudgetPlanner
from models.expense import Expense, ExpenseType

class TestExpenseCategoryNode(unittest.TestCase):

    def test_create_node(self):
        housing = ExpenseCategoryNode("Housing")

        self.assertEqual(housing.name, "Housing")
        self.assertEqual(housing.children, [])

    def test_create_default_category_tree(self):
        expenses = create_default_category_tree()

        #verify the root node is named Expenses
        self.assertEqual(expenses.name, "Expenses")

        #verify the root contains three first level categories
        self.assertEqual(len(expenses.children), 3)

        #verify recursive search find subcategories across all three branches
        self.assertIsNotNone(expenses.find_category("Rent"))
        self.assertIsNotNone(expenses.find_category("Groceries"))
        self.assertIsNotNone(expenses.find_category("Car Insurance"))

    def test_category_tree_integration(self):
        planner = BudgetPlanner()

        #search for a category within the planner's Tree
        category = planner.category_root.find_category("Rent")
        self.assertIsNotNone(category)

        #create an expense using the category node
        expense = Expense(
            1200.00,
            date(2026, 11, 30),
            "Monthly rent",
            ExpenseType.ESSENTIAL,
            category
        )

        #add the expense to the budgetplanner
        planner.add_expense(expense)

        #verify the expense references the correct category node
        self.assertIs(planner.expenses[0].category, category)

        #verify the expense was included in financial calculations
        self.assertEqual(planner.calculate_total_expenses(), 1200.00)

    def test_get_all_categories(self):
        expenses = create_default_category_tree()

        #retrieve all categories using recursive traversal
        categories = expenses.get_all_categories()

        #verify all categories are returned in preorder
        self.assertEqual(categories, [
            "Expenses",
            "Housing",
            "Rent",
            "Utilities",
            "Internet",
            "Food",
            "Groceries",
            "Restaurants",
            "Transportation",
            "Gas",
            "Car Payment",
            "Car Insurance"
        ])

    def test_add_child(self):
        #create a parent category and a chidl category
        housing = ExpenseCategoryNode("Housing")
        rent = ExpenseCategoryNode("Rent")

        #add the child to the parent category
        housing.add_child(rent)

        #verify the parent contains the correct child node
        self.assertEqual(len(housing.children), 1)
        self.assertIs(housing.children[0], rent)

    def test_find_category(self):
        expenses = create_default_category_tree()

        #search for an existing subcategory
        result = expenses.find_category("Rent")

        #verify the category was found and has the correct name
        self.assertIsNotNone(result)
        self.assertEqual(result.name, "Rent")

    def test_find_category_not_found(self):
        expenses = create_default_category_tree()

        #search for a cateogry that does not exist
        result = expenses.find_category("Entertainment")

        #verify the search returns None
        self.assertIsNone(result)
