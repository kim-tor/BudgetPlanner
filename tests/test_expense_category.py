import unittest
from models.expense_category import ExpenseCategoryNode

class TestExpenseCategoryNode(unittest.TestCase):

    def test_create_node(self):
        housing = ExpenseCategoryNode("Housing")

        self.assertEqual(housing.name, "Housing")
        self.assertEqual(housing.children, [])

#create the root category
expenses = ExpenseCategoryNode('Expenses')

#create the first level categories
housing = ExpenseCategoryNode('Housing')
food = ExpenseCategoryNode('Food')
transportation = ExpenseCategoryNode('Transportation')

#create the second level categories
rent = ExpenseCategoryNode('Rent')
utilities = ExpenseCategoryNode('Utilities')
internet = ExpenseCategoryNode('Internet')
groceries = ExpenseCategoryNode('Groceries')
restaurants = ExpenseCategoryNode("Restaurants")
gas = ExpenseCategoryNode("Gas")
car_payment = ExpenseCategoryNode("Car Payment")
car_insurance = ExpenseCategoryNode("Car Insurance")



#connect the nodes
expenses.add_child(housing)
expenses.add_child(food)
expenses.add_child(transportation)

#housing subcateogries
housing.add_child(rent)
housing.add_child(utilities)
housing.add_child(internet)

#food subcategories
food.add_child(groceries)
food.add_child(restaurants)

#transportation subcategories
transportation.add_child(gas)
transportation.add_child(car_payment)
transportation.add_child(car_insurance)



print(expenses.name)

for category in expenses.children:
    print(category.name)

    for subcategory in category.children:
        print("  ", subcategory.name)

result = expenses.find_category("Rent")
if result:
    print("Category found:", result.name)
else:
    print("Category not found")

result = expenses.find_category("Groceries")
print(result)