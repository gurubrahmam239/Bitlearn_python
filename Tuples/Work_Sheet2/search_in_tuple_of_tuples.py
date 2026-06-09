
"""
Description: Check if a specified value is present in any of the inner tuples in a tuple of tuples.
This teaches how to search through nested tuples, which is useful in multi-dimensional data handling.
Input: t = (('Red', 'White', 'Blue'), ('Green', 'Pink', 'Purple'), ('Orange', 'Yellow', 'Lime')), Check: 'White'
Output: True
"""
#Function to check if a value exists in a tuple of tuples
def check_value(t, value):
    found = any(value in inner_tuple for inner_tuple in t)
    print(found)

#Input tuple of tuples
t = (
    ('Red', 'White', 'Blue'),
    ('Green', 'Pink', 'Purple'),
    ('Orange', 'Yellow', 'Lime')
)
#Function call
check_value(t, 'White')