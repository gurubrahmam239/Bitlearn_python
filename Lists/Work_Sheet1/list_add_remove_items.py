
"""
Adding and Removing Items
Append "orange" to the fruits list.
Insert "mango" at the second position.
Remove "apple" from the list.
Use the pop() method to remove the last item.
Clear the entire list.
"""
#Create a list
fruits = ["apple", "banana", "cherry"]
#Append "orange"
fruits.append("orange")
#Insert "mango" at the second position
fruits.insert(1, "mango")
#Remove "apple"
fruits.remove("apple")
#Remove the last item
fruits.pop()
#Clear the entire list
fruits.clear()
#Print the final list
print(fruits)