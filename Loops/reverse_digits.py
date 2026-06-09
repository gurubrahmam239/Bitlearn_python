
"""
Take an integer input and print its digits in reverse order (don’t use slicing or strings).

"""
#Function to print digits in reverse order
def reverse_digits(number):
    while number > 0:
        digit = number % 10
        print(digit, end="")
        number //= 10
#User input
num = int(input("Enter a number: "))
#Function call
reverse_digits(num)