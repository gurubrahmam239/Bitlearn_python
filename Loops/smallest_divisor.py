
"""
Input a number and find its smallest divisor greater than 1 (using only loops).
"""
#Function to find the smallest divisor greater than 1
def smallest_divisor(number):
    for divisor in range(2, number + 1):
        if number % divisor == 0:
            print("Smallest divisor:", divisor)
            break
#User input
num = int(input("Enter a number: "))
#Function call
smallest_divisor(num)