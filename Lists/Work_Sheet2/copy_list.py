
"""
Task: Write a Python program to clone or copy a list.
Sample input: [1, 2, 3, 4]
Output: [1, 2, 3, 4]
"""
#Function to copy a list
def copy_list(lst):
    copied_list = lst.copy()
    print(copied_list)

#Input list
lst = [1, 2, 3, 4]

#Function call
copy_list(lst)