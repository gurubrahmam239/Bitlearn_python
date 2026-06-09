
"""
Minimum Rotations to Get the Original String
Explanation: Count the rotations needed for a string to return to its original form.
Input: "abcde"
Expected Output: 5
"""
#Function to find minimum rotations needed
def minimum_rotations(text):
    count = 0
    rotated = text

    while True:
        rotated = rotated[1:] + rotated[0]
        count += 1

        if rotated == text:
            print("Minimum Rotations:", count)
            break

#Input string
text = "abcde"

#Function call
minimum_rotations(text)