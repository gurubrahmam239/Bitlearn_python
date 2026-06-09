
"""
Description: Convert a tuple of positive integers into a single integer by concatenating their values.
This is a common data transformation task, often seen in problems that require generating a unique number from a sequence.
Input: t = (1, 2, 3)
Output: 123
"""
#Function to convert a tuple into a single integer
def tuple_to_integer(t):
    result = int(''.join(str(num) for num in t))
    print(result)
#Input tuple
t = (1, 2, 3)
#Function call
tuple_to_integer(t)