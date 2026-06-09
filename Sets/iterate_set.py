
"""
Iterate over a set in Python
Story: You want to see every animal in your mini zoo, but the order doesn't matter.
Sample Input:
animals = {"lion", "tiger", "bear"}
Tip: The order may change every time. When is this helpful?
"""

#Function to iterate over a set
def show_animals(animals):
    for animal in animals:
        print(animal)

#Input set
animals = {"lion", "tiger", "bear"}

#Function call
show_animals(animals)