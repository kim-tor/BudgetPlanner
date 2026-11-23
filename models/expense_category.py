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
