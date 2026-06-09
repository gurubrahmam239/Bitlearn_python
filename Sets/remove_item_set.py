
"""
Python - Remove items from Set
Story: You want to take out an old toy from your toy box.
Sample Input:
toys = {"robot", "car", "doll"}
 remove "doll"
Sample Output
{"robot", "car"}
Tip: What’s the difference between remove and discard if the item isn't there?
"""

#Function to remove an item from a set
def remove_toy(toys, item):
    toys.remove(item)
    print(toys)

#Input set
toys = {"robot", "car", "doll"}

#Function call
remove_toy(toys, "doll")