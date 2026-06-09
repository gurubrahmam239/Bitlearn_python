
"""
Take an integer and, using only loops, sum its digits repeatedly until only a single digit remains.
Example: 9875 → 9+8+7+5=29 → 2+9=11 → 1+1=2
"""
#Function to reduce a number to a single digit
def single_digit_sum(number):
    while number >= 10:
        digit_sum = 0

        while number > 0:
            digit_sum += number % 10
            number //= 10

        number = digit_sum

    print(number)
#User input
num = int(input("Enter a number: "))
#Function call
single_digit_sum(num)