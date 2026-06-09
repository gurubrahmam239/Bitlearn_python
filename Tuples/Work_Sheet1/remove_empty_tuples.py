
"""
Description: Remove all empty tuples from a list of tuples and print the cleaned list.
This is useful for sanitizing input data before processing.
Input: lst = [(), (), ('a', 'b'), ('c',)]
Output: [('a', 'b'), ('c',)]
"""
#Function to remove empty tuples
def remove_empty_tuples(lst):
    result = [t for t in lst if t]
    print(result)
#Input list
lst = [(), (), ('a', 'b'), ('c',)]
#Function call
remove_empty_tuples(lst)