
"""
Python - Maximum and Minimum in a Set
Story: You played some games. What’s your best and worst score?
Sample Input:
scores = {3, 7, 10, 2, 9}
Sample Output:
Max: 10
Min: 2

Tip: What Python functions can help you find biggest and smallest?
"""

#Function to find maximum and minimum values in a set
def find_max_min(scores):
    print("Max:", max(scores))
    print("Min:", min(scores))

#Input set
scores = {3, 7, 10, 2, 9}

#Function call
find_max_min(scores)