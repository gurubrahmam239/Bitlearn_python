
"""
Print a hollow square pattern of size n (n ≥ 3).
Example for n = 5:
*****
*   *
*   *
*   *
*****
"""

#Function to print a hollow square pattern
def hollow_square(size):
    for row in range(size):
        for col in range(size):
            if row == 0 or row == size - 1 or col == 0 or col == size - 1:
                print("*", end="")
            else:
                print(" ", end="")
        print()

#User input
n = int(input("Enter size of square: "))

#Function call
hollow_square(n)