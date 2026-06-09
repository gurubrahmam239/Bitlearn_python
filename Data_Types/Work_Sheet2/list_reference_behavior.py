
"""
Given x = [1, 2, 3] and y = x, then x[0] = 9. What are the values of x and y? Explain the behavior.
"""
#Demonstrating list reference behavior
x = [1, 2, 3]
y = x
x[0] = 9
print("x =", x)
print("y =", y)

"""
OP:
x = [9, 2, 3]
y = [9, 2, 3]
"""
