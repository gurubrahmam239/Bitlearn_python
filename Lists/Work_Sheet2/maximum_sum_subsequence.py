
"""
Task: Write a Python function to find the maximum sum sub-sequence in a list (sub-sequence, not necessarily contiguous).
Sample input: [2, -1, 2, 3, 4, -5]
Output: 11
(The maximum sum subsequence is 2 + 2 + 3 + 4)
"""
#Function to find maximum sum subsequence
def max_sum_subsequence(lst):
    total = 0

    for num in lst:
        if num > 0:
            total += num

    print(total)

#Input list
lst = [2, -1, 2, 3, 4, -5]

#Function call
max_sum_subsequence(lst)