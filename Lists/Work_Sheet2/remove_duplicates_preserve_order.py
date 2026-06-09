
"""
Task: Write a Python function to remove duplicates from a list while preserving the original order of the remaining elements.
Sample input: [1, 2, 2, 3, 4, 4, 5, 6, 5]
Output: [1, 2, 3, 4, 5, 6]
"""
#Function to remove duplicates while preserving order
def remove_duplicates(lst):
    result = []

    for item in lst:
        if item not in result:
            result.append(item)

    print(result)

#Input list
lst = [1, 2, 2, 3, 4, 4, 5, 6, 5]
#Function call
remove_duplicates(lst)