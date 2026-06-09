
"""
Task: Write a Python program to find the common elements between two lists.
Sample input: [1, 2, 3, 4], [3, 4, 5, 6]
Output: [3, 4]
"""
#Function to find common elements between two lists
def common_elements(list1, list2):
    result = []

    for item in list1:
        if item in list2:
            result.append(item)

    print(result)

#Input lists
list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]

#Function call
common_elements(list1, list2)