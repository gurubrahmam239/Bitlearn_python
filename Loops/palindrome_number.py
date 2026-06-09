
"""
Check if the input number reads the same backward as forward, using only loops and arithmetic.

"""
#Function to check whether a number is a palindrome
def is_palindrome(number):
    original = number
    reversed_num = 0

    while number > 0:
        digit = number % 10
        reversed_num = reversed_num * 10 + digit
        number //= 10

    if original == reversed_num:
        print("Palindrome")
    else:
        print("Not Palindrome")

#User input
num = int(input("Enter a number: "))

#Function call
is_palindrome(num)