
"""
For a given number, print its multiplication table from 1 to 10, but don’t use the * operator.
"""
#Function to print multiplication table without using *
def print_table(number):
    for i in range(1, 11):
        product = 0

        for _ in range(i):
            product += number

        print(f"{number}x{i}={product}")

#Test case
print_table(5)