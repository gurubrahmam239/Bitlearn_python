
"""
Question: Write a recursive function sum_list(lst) to return the sum of all elements in a list.
Sample data:
print(sum_list([1, 2, 3, 4]))
Expected output:
10
"""
#Recursive function to find the sum of list elements
def sum_list(numbers):
    if len(numbers) == 0:
        return 0
    return numbers[0] + sum_list(numbers[1:])

#Test case
print(sum_list([1, 2, 3, 4]))