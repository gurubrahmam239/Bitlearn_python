
"""
Input a number and count how many digits it contains, using only arithmetic and loops.
"""
#Function to count the digits in a number
def count_digits(number):
    digit_count = 0

    if number == 0:
        digit_count = 1
    else:
        while number > 0:
            digit_count += 1
            number //= 10

    print("Number of digits:", digit_count)

#User input
num = int(input("Enter a number: "))

#Function call
count_digits(num)