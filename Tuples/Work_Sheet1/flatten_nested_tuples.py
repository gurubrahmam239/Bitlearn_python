
"""
Description: Convert a tuple of nested tuples into a single flat tuple.
Flattening data structures is often needed for uniform data processing and analysis.
Input: t = ((1, 2), (3, 4), (5, 6))
Output: (1, 2, 3, 4, 5, 6)
"""
#Function to flatten a tuple of nested tuples
def flatten_tuple(t):
    result = tuple(item for subtuple in t for item in subtuple)
    print(result)
#Input tuple
t = ((1, 2), (3, 4), (5, 6))
#Function call
flatten_tuple(t)