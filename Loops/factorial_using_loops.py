
"""
Take a number as input and calculate its factorial using loops (no recursion).

"""
#Function to calculate factorial using loops
def factorial(number):
    result = 1

    for i in range(1, number + 1):
        result *= i

    print("Factorial:", result)

#User input
num = int(input("Enter a number: "))

#Function call
factorial(num)