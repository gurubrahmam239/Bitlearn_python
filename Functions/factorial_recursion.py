
"""
Question: Write a function factorial(n) that uses recursion to calculate the factorial of a number.
Sample data:
print(factorial(5))
Expected output:
120
"""

#Recursive function to find factorial
def factorial(num):
    if num == 0 or num == 1:
        return 1
    return num * factorial(num - 1)

#Test case
print(factorial(5))