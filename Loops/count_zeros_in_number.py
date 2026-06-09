
"""
Input an integer and count how many times 0 appears in it (no strings or lists).
"""
#Function to count zeros in a number
def count_zeros(number):
    zero_count = 0
    if number == 0:
        zero_count = 1
    else:
        while number > 0:
            digit = number % 10
            if digit == 0:
                zero_count += 1
            number //= 10
    print("Number of zeros:", zero_count)

#User input
num = int(input("Enter a number: "))

#Function call
count_zeros(num)