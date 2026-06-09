
"""
Task: Write a Python program to create a list of even numbers from a given list using list comprehension.
Sample input: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
Output: [2, 4, 6, 8, 10]
"""
#Function to create a list of even numbers
def even_numbers(numbers):
    even_list = [num for num in numbers if num % 2 == 0]
    print(even_list)
#Input list
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#Function call
even_numbers(numbers)