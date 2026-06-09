
"""
Ask for two numbers and compute their Greatest Common Divisor (GCD) using repeated subtraction or division with loops.
"""
#Function to find GCD using repeated division (Euclidean Algorithm)
def find_gcd(first_num, second_num):
    while second_num != 0:
        first_num, second_num = second_num, first_num % second_num

    return first_num

#User input
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

#Display result
print("GCD:", find_gcd(num1, num2))