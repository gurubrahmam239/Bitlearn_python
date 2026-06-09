
"""
Print the sum of all odd numbers from 1 up to n (inclusive), using loops only.
"""
#Function to find the sum of odd numbers from 1 to n
def sum_of_odds(limit):
    total = 0

    for num in range(1, limit + 1):
        if num % 2 != 0:
            total += num

    print("Sum of odd numbers:", total)

#User input
n = int(input("Enter a number: "))

#Function call
sum_of_odds(n)