
"""
Question: Write a function sign(num) that returns 'Positive' if num > 0, 'Negative' if num < 0, and 'Zero' if num == 0.
Sample data:
print(sign(10))
print(sign(-4))
print(sign(0))
Expected output:
Positive
Negative
Zero
"""
#Function to identify the sign of a number
def sign(number):
    if number > 0:
        return "Positive"
    elif number < 0:
        return "Negative"
    else:
        return "Zero"

#Test cases
print(sign(10))
print(sign(-4))
print(sign(0))