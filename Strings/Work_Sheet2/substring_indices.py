"""
Extract Indices of Substring Matches
Explanation: Find all starting positions of a substring in a string.
Input: String = "abracadabra", Substring = "abra"
Expected Output: [0, 7]
"""
#Function to find all indices of a substring
def find_indices(text, sub):
    indices = []

    for i in range(len(text)):
        if text[i:i+len(sub)] == sub:
            indices.append(i)

    print(indices)

#Input
text = "abracadabra"
sub = "abra"

#Function call
find_indices(text, sub)