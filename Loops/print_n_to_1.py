
"""
Print all numbers from n down to 1 using a single loop.
"""
#Function to print numbers from n down to 1
def print_reverse(limit):
    for num in range(limit, 0, -1):
        print(num)

#User input
n = int(input("Enter a number: "))

#Function call
print_reverse(n)