
"""
Description: Find all unique elements present in a tuple of tuples using set logic.
This teaches set operations and how to process nested iterable structures.
Input: t = ((1, 2), (2, 3), (4, 5))
Output: {1, 2, 3, 4, 5}
"""
#Function to find unique elements in a tuple of tuples
def unique_elements(t):
    result = set()

    for subtuple in t:
        result.update(subtuple)

    print(result)
#Input tuple
t = ((1, 2), (2, 3), (4, 5))
#Function call
unique_elements(t)