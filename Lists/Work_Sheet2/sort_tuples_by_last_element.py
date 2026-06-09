
"""
Task: Write a Python program to get a list, sorted in increasing order by the last element in each tuple from a given list of non-empty tuples.
Sample input: [(2, 5), (1, 2), (4, 4), (2, 3), (2, 1)]
Output: [(2, 1), (1, 2), (2, 3), (4, 4), (2, 5)]
"""
#Function to sort tuples by their last element
def sort_tuples(data):
    result = sorted(data, key=lambda x: x[-1])
    print(result)
#Input list of tuples
data = [(2, 5), (1, 2), (4, 4), (2, 3), (2, 1)]
#Function call
sort_tuples(data)