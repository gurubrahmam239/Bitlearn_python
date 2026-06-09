
"""
Input n and print the nth Fibonacci number using only variable updates and a loop (no lists, no recursion).
"""
#Function to find the nth Fibonacci number using a loop
def fibonacci(n):
    first = 0
    second = 1
    if n == 0:
        return first
    elif n == 1:
        return second
    for _ in range(2, n + 1):
        next_num = first + second
        first = second
        second = next_num
    return second
#User input
n = int(input("Enter n: "))
#Display result
print(fibonacci(n))