
"""
Question: Write a function calculate(a, b) that returns both the sum and difference of a and b.
Sample data:
s, d = calculate(10, 3)
print("Sum:", s)
print("Difference:", d)
Expected output:
Sum: 13
Difference: 7
"""
#Function to return sum and difference of two numbers
def calculate(first_num, second_num):
    total = first_num + second_num
    difference = first_num - second_num
    return total, difference

#Function call
s, d = calculate(10, 3)

print("Sum:", s)
print("Difference:", d)