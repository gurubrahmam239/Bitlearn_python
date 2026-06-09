
"""
Description: For each tuple in a list, calculate the sum of its elements and print a list of the results.
Summing elements within tuples is essential for data aggregation and analysis.
Input: lst = [(1, 2), (2, 3), (3, 4)]
Output: [3, 5, 7]
"""
#Function to calculate the sum of elements in each tuple
def tuple_sums(lst):
    result = [sum(t) for t in lst]
    print(result)
#Input list
lst = [(1, 2), (2, 3), (3, 4)]
#Function call
tuple_sums(lst)