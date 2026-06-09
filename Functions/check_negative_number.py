
"""
Question: Write a function is_negative(number) that returns True if the number is negative, else False.
Sample data:
print(is_negative(-7))
print(is_negative(0))
Expected output:
True
False
"""
#Function to check whether a number is negative
def is_negative(value):
    return value < 0

#Test cases
print(is_negative(-7))
print(is_negative(0))