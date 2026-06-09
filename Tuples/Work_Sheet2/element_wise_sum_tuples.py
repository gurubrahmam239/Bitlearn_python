
"""
Description: Compute the element-wise sum of multiple tuples of equal length.
This exercise teaches how to combine tuples by adding corresponding elements, often used in mathematical and data processing tasks.
Input: t1 = (1, 2, 3, 4), t2 = (3, 5, 2, 1), t3 = (2, 2, 3, 1)
Output: (6, 9, 8, 6)
"""
#Function to compute element-wise sum of tuples
def element_wise_sum(t1, t2, t3):
    result = tuple(a + b + c for a, b, c in zip(t1, t2, t3))
    print(result)

#Input tuples
t1 = (1, 2, 3, 4)
t2 = (3, 5, 2, 1)
t3 = (2, 2, 3, 1)
#Function call
element_wise_sum(t1, t2, t3)