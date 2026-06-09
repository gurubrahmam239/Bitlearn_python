
"""
List Methods Practice
Log Session a list: colors = ["red", "green", "blue", "green"].
Use the count() method to find how many times "green" appears.
Use the index() method to find the position of "blue".
Reverse the list using the reverse() method.
Clear the list using the clear() method.
"""
#Create a list
colors = ["red", "green", "blue", "green"]

#Count occurrences of "green"
print("Count of green:", colors.count("green"))

#Find index of "blue"
print("Index of blue:", colors.index("blue"))

#Reverse the list
colors.reverse()
print("Reversed List:", colors)

#Clear the list
colors.clear()
print("After Clear:", colors)