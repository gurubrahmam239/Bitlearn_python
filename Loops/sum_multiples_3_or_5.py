
"""
Using only loops and arithmetic, compute the sum of all numbers below 1000 that are multiples of 3 or 5.
"""
#Function to find the sum of multiples of 3 or 5 below 1000
def sum_of_multiples():
    total = 0
    for num in range(1, 1000):
        if num % 3 == 0 or num % 5 == 0:
            total += num
    print("Sum:", total)
#Function call
sum_of_multiples()