from models.savings_goal import SavingsGoal
from models.expense import Expense, ExpenseType
from models.income_entry import IncomeEntry
from models.expense_category import ExpenseCategoryNode, create_default_category_tree

class BudgetPlanner:
    def __init__(self):
        self.incomes = []
        self.expenses = []
        self.savings_goals: list[SavingsGoal] = []
        self.category_root: ExpenseCategoryNode = create_default_category_tree()

    def add_income(self, income: IncomeEntry) -> None:
        self.incomes.append(income)

    def add_expense(self, expense: Expense) -> None:
        self.expenses.append(expense)
        
    def add_savings_goal(self, goal: SavingsGoal) -> None:
        self.savings_goals.append(goal)

    def calculate_total_income(self) -> float:
        return sum(income.amount for income in self.incomes)

    def calculate_total_expenses(self) -> float:
        return sum(expense.amount for expense in self.expenses)

    def calculate_expenses_by_type(self, expense_type) -> float:
        return sum(
            expense.amount
            for expense in self.expenses
            if expense.expense_type == expense_type
        )

    def calculate_available_funds(self) -> float:
        return self.calculate_total_income() - self.calculate_total_expenses()

    def calculate_total_monthly_savings_pledged(self) -> float:
        return sum(goal.monthly_contribution for goal in self.savings_goals)

    def calculate_unallocated_funds(self) -> float:
        return self.calculate_available_funds() - self.calculate_total_monthly_savings_pledged()
