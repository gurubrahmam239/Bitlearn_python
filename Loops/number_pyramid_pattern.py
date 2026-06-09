
"""
For a given number of rows, print the following number pyramid pattern:
1
1 2
1 2 3
...
1 2 ... n
"""
#Function to print number pyramid pattern
def number_pyramid(rows):
    for i in range(1, rows + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

#User input
n = int(input("Enter number of rows: "))

#Function call
number_pyramid(n)