
"""
Task: Write a Python program to multiply all the items in a list.
Sample input: [1, 2, 3, 4]
Output: 24
"""
#Function to multiply all items in a list
def multiply_list(numbers):
    product = 1

    for num in numbers:
        product *= num

    print(product)

#Input list
numbers = [1, 2, 3, 4]

#Function call
multiply_list(numbers)