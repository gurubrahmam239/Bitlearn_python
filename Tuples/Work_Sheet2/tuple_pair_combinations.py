
"""
Description: Find all possible pair combinations from two tuples, combining each element from the first tuple with each from the second.
This problem introduces the concept of Cartesian product and is useful for combinatorial tasks.
Input: t1 = (1, 2), t2 = (3, 4)
Output: [(1, 3), (1, 4), (2, 3), (2, 4)]
"""
#Function to find all pair combinations
def pair_combinations(t1, t2):
    result = [(x, y) for x in t1 for y in t2]
    print(result)
#Input tuples
t1 = (1, 2)
t2 = (3, 4)
#Function call
pair_combinations(t1, t2)