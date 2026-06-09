
"""
Given two pin logic levels (0 or 1), print the type of logic gate output if these were inputs to an AND, OR, and XOR gate.
Input: 1, 0
Output: AND: 0, OR: 1, XOR: 1
"""

#Input pin logic levels
a = 1
b = 0

#Logic gate outputs
and_output = a & b
or_output = a | b
xor_output = a ^ b

#Print results
print("AND:", and_output)
print("OR:", or_output)
print("XOR:", xor_output)