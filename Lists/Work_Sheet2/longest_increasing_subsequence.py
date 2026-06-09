
"""
Task: Write a Python function to find the length of the longest increasing sub-sequence in a list of numbers.
Sample input: [10, 22, 9, 33, 21, 50, 41, 60, 80]
Output: 6
(The longest increasing subsequence is [10, 22, 33, 50, 60, 80])
"""
#Function to find the length of the longest increasing subsequence
def longest_increasing_subsequence(nums):
    n = len(nums)
    lis = [1] * n

    for i in range(1, n):
        for j in range(i):
            if nums[i] > nums[j]:
                lis[i] = max(lis[i], lis[j] + 1)

    print(max(lis))

#Input list
nums = [10, 22, 9, 33, 21, 50, 41, 60, 80]

#Function call
longest_increasing_subsequence(nums)