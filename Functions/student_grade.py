
"""
Question: Write a function grade(score) that returns 'A' if score ≥ 90, 'B' if 80 ≤ score < 90, 'C' if 70 ≤ score < 80, and 'F' for anything less.
Sample data:
print(grade(85))
print(grade(72))
print(grade(50))
Expected output:
B
C
F
"""
#Function to determine the grade based on score
def grade(marks):
    if marks >= 90:
        return 'A'
    elif marks >= 80:
        return 'B'
    elif marks >= 70:
        return 'C'
    else:
        return 'F'

#Test cases
print(grade(85))
print(grade(72))
print(grade(50))