
"""
Question: Write a recursive function fibonacci(n) that returns the nth Fibonacci number.
Sample data:
print(fibonacci(6))
Expected output:
8
"""
#Recursive function to find the nth Fibonacci number
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) +fibonacci(n-2)

#Test case
print(fibonacci(6))