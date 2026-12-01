class ExpenseCategoryNode:
    def __init__(self, name):
        self.name = name #category's name
        self.children = [] #empty list to hold subcategories

    def add_child(self, child):
        self.children.append(child) #adds the node to the current category's children list

    def find_category(self, name):
        if self.name == name:
            return self
        for child in self.children:
            result = child.find_category(name) #recursively searches the child's Tree

            if result:
                return result
        return None

    def get_all_categories(self):
        #initialize list with current node's name
        categories = [self.name]

        for child in self.children:
            #recursively retrieve categories from each child
            categories.extend(child.get_all_categories())

        return categories


def create_default_category_tree():
    #create the root category
    expenses = ExpenseCategoryNode("Expenses")
    # create the root category
    expenses = ExpenseCategoryNode('Expenses')

    # create the first level categories
    housing = ExpenseCategoryNode('Housing')
    food = ExpenseCategoryNode('Food')
    transportation = ExpenseCategoryNode('Transportation')

    # create the second level categories
    rent = ExpenseCategoryNode('Rent')
    utilities = ExpenseCategoryNode('Utilities')
    internet = ExpenseCategoryNode('Internet')
    groceries = ExpenseCategoryNode('Groceries')
    restaurants = ExpenseCategoryNode("Restaurants")
    gas = ExpenseCategoryNode("Gas")
    car_payment = ExpenseCategoryNode("Car Payment")
    car_insurance = ExpenseCategoryNode("Car Insurance")

    # connect the nodes
    expenses.add_child(housing)
    expenses.add_child(food)
    expenses.add_child(transportation)

    # housing subcateogries
    housing.add_child(rent)
    housing.add_child(utilities)
    housing.add_child(internet)

    # food subcategories
    food.add_child(groceries)
    food.add_child(restaurants)

    # transportation subcategories
    transportation.add_child(gas)
    transportation.add_child(car_payment)
    transportation.add_child(car_insurance)

    return expenses
