
"""
Check if a given number is a perfect number (sum of divisors excluding itself), using only loops.
"""
#Function to check whether a number is a perfect number
def check_perfect_number(number):
    divisor_sum = 0

    for divisor in range(1, number):
        if number % divisor == 0:
            divisor_sum += divisor

    if divisor_sum == number:
        print("Perfect Number")
    else:
        print("Not a Perfect Number")

#User input
num = int(input("Enter a number: "))

#Function call
check_perfect_number(num)