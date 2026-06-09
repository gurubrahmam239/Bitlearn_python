
"""
17. Shopping Cart: OOP for Online Stores
Scenario:
Simulate adding/removing items and computing the bill in an online store.

What you’ll learn:
Real-world application of classes
Encapsulation and methods

Task:
Design a ShoppingCart class with add, remove, and total methods.

Example:
Add "Book" (2 × 200) and "Pen" (5 × 20); show total.

Expected Output:
500
"""
#ShoppingCart class
class ShoppingCart:
    def __init__(self):
        self.items = []

    def add(self, name, quantity, price):
        self.items.append((name, quantity, price))

    def remove(self, name):
        self.items = [item for item in self.items if item[0] != name]

    def total(self):
        total_amount = 0
        for name, quantity, price in self.items:
            total_amount += quantity * price
        return total_amount

#Create ShoppingCart object
cart = ShoppingCart()

#Add items
cart.add("Book", 2, 200)
cart.add("Pen", 5, 20)

#Print total bill
print(cart.total())