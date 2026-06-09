
"""
Task: Write a Python program to remove duplicates from a list.
Sample input: [1, 2, 3, 2, 4, 3, 5]
Output: [1, 2, 3, 4, 5]
"""
#Function to remove duplicates from a list
def remove_duplicates(numbers):
    result = []

    for num in numbers:
        if num not in result:
            result.append(num)

    print(result)

#Input list
numbers = [1, 2, 3, 2, 4, 3, 5]

#Function call
remove_duplicates(numbers)