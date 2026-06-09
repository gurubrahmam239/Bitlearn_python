
"""
Task: Write a Python function to check if a given list is a palindrome (reads the same forwards and backwards).
Sample input: [1, 2, 3, 2, 1]
Output: True
"""
#Function to check if a list is a palindrome
def is_palindrome(lst):
    print(lst == lst[::-1])
#Input list
lst = [1, 2, 3, 2, 1]
#Function call
is_palindrome(lst)