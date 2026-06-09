
"""
Question: Write a function min_max(numbers) that returns both the smallest and largest number in a list (use returning multiple values).
Sample data:
small, large = min_max([8, 3, 5, 2, 10])
print("Smallest:", small)
print("Largest:", large)
Expected output:
Smallest: 2
Largest: 10
"""
#Function to find the smallest and largest numbers
def min_max(values):
    return min(values), max(values)

#Function call
small, large = min_max([8, 3, 5, 2, 10])

print("Smallest:", small)
print("Largest:", large)