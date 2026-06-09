
"""
Sorting and Copying Lists
Log Session a list of numbers: [3, 1, 4, 2, 5].
Sort the list in ascending order.
Sort the list in descending order.
Copy the sorted list to a new list.
Print both lists to verify they are separate copies
"""
#Create a list of numbers
numbers = [3, 1, 4, 2, 5]

#Sort in ascending order
numbers.sort()
print("Ascending Order:", numbers)

#Sort in descending order
numbers.sort(reverse=True)
print("Descending Order:", numbers)

#Copy the list
copied_list = numbers.copy()

#Print both lists
print("Original List:", numbers)
print("Copied List:", copied_list)