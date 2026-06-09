
"""
Description: Sort a list of tuples by the total number of digits across all elements in each tuple.
This requires counting the digits and sorting accordingly, which strengthens comprehension of tuple processing.
Input: lst = [(1, 2), (10, 11), (3, 44)]
Output: [(1, 2), (3, 44), (10, 11)]
"""
#Function to sort tuples by total number of digits
def sort_by_digits(lst):
    result = sorted(lst, key=lambda x: sum(len(str(num)) for num in x))
    print(result)

#Input list
lst = [(1, 2), (10, 11), (3, 44)]

#Function call
sort_by_digits(lst)