
"""
Print all 3-digit numbers such that the sum of the cubes of their digits equals the number itself.
Example: 153 → 1³ + 5³ + 3³ = 153
"""
#Function to print all 3-digit Armstrong numbers
def print_armstrong_numbers():
    for num in range(100, 1000):
        temp = num
        cube_sum = 0

        while temp > 0:
            digit = temp % 10
            cube_sum += digit ** 3
            temp //= 10

        if cube_sum == num:
            print(num)

#Function call
print_armstrong_numbers()