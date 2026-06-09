
"""
For n rows, print a right-aligned triangle pattern:
    *
   **
  ***
 ****
*****
"""
#Function to print a right-aligned triangle
def right_aligned_triangle(rows):
    for i in range(1, rows + 1):
        spaces = rows - i
        stars = i

        print(" " * spaces + "*" * stars)

#User input
n = int(input("Enter number of rows: "))

#Function call
right_aligned_triangle(n)