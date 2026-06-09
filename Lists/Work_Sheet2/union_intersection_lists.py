
"""
Task: Write a Python function to find the union and intersection of two lists.
Sample input: [1, 2, 3, 4], [3, 4, 5, 6]
Output: Union: [1, 2, 3, 4, 5, 6]
Intersection: [3, 4]
"""
#Function to find union and intersection of two lists
def union_intersection(list1, list2):
    union = list(set(list1 + list2))
    intersection = list(set(list1) & set(list2))

    print("Union:", union)
    print("Intersection:", intersection)
#Input lists
list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]
#Function call
union_intersection(list1, list2)