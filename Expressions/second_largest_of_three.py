
"""
Find the Second Largest of Three Numbers
Write an expression (no functions, no if) to get the second largest value among three numbers.
Sample Input: a = 20, b = 12, c = 18
"""
#Find the second largest of three numbers
a = 20
b = 12
c = 18
second_largest = a + b + c - max(a, b, c) - min(a, b, c)
print(second_largest)