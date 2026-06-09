
"""
Task: Write a Python function to find the longest common subsequence between two lists.
Sample input: [1, 3, 4, 1, 2, 3, 4, 1], [3, 4, 1, 2, 1, 3]
Output: [3, 4, 1, 3]
"""
#Function to find the longest common subsequence
def lcs(list1, list2):
    m = len(list1)
    n = len(list2)

    dp = [[[] for j in range(n + 1)] for i in range(m + 1)]

    for i in range(m):
        for j in range(n):
            if list1[i] == list2[j]:
                dp[i + 1][j + 1] = dp[i][j] + [list1[i]]
            else:
                if len(dp[i][j + 1]) > len(dp[i + 1][j]):
                    dp[i + 1][j + 1] = dp[i][j + 1]
                else:
                    dp[i + 1][j + 1] = dp[i + 1][j]

    print(dp[m][n])
#Input lists
list1 = [1, 3, 4, 1, 2, 3, 4, 1]
list2 = [3, 4, 1, 2, 1, 3]
#Function call
lcs(list1, list2)