
"""
Task: Write a Python program to check if a list is empty or not.
Sample input: []
Output: List is empty
"""
#Function to check whether a list is empty
def check_list(lst):
    if len(lst) == 0:
        print("List is empty")
    else:
        print("List is not empty")

#Input list
lst = []

#Function call
check_list(lst)