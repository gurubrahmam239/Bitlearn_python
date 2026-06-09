
"""
Task: Write a Python function to find the k-th smallest element in a list.
Sample input: [7, 10, 4, 3, 20, 15], k = 3
Output: 7
"""
#Function to find the k-th smallest element
def kth_smallest(numbers, k):
    numbers.sort()
    print(numbers[k - 1])
#Input
numbers = [7, 10, 4, 3, 20, 15]
k = 3
#Function call
kth_smallest(numbers, k)