
"""
Generate a Random Binary String
Explanation: Log Session a string of a given length containing only random 0s and 1s.
Input: Length = 8
Expected Output: e.g., "10101001"
"""
import random

#Function to generate a random binary string
def random_binary(length):
    binary = ""

    for i in range(length):
        binary += random.choice("01")

    print(binary)

#Input length
length = 8

#Function call
random_binary(length)