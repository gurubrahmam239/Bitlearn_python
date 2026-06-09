
"""
For n rows, print the following double triangle pattern:

*
**
***
**
*

"""
#Function to print a double triangle pattern
def double_triangle(rows):
    # Upper half
    for i in range(1, rows + 1):
        print("*" * i)

    # Lower half
    for i in range(rows - 1, 0, -1):
        print("*" * i)

#User input
n = int(input("Enter number of rows: "))

#Function call
double_triangle(n)