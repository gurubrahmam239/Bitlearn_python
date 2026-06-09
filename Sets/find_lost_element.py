
"""
Python Set difference to find lost element from a duplicated array
Story: You had four marbles yesterday, now one is missing. Which one?
Sample Input:
yesterday = [1, 2, 3, 4]
today = [1, 4, 2]
Sample Output:
3
"""
# Function to find the lost element
def find_lost_element(yesterday, today):
    lost = set(yesterday) - set(today)
    print(*lost)

# Input lists
yesterday = [1, 2, 3, 4]
today = [1, 4, 2]

# Function call
find_lost_element(yesterday, today)