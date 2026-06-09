
"""
Description: Calculate the product by multiplying all the numbers in a tuple.
This is useful for aggregate calculations and is commonly found in mathematical programming and statistics.
Input: t = (4, 3, 2, 2, -1, 18)
Output: -864
"""
#Function to find the product of all numbers in a tuple
def tuple_product(t):
    product = 1

    for num in t:
        product *= num

    print(product)
#Input tuple
t = (4, 3, 2, 2, -1, 18)
#Function call
tuple_product(t)