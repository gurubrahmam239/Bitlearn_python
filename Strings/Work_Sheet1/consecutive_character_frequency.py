
"""
Frequency of Consecutive Characters
Explanation: Count how many times each character repeats in sequence.
Input: "aabccddd"
Expected Output: {'a': 2, 'b': 1, 'c': 2, 'd': 3}
"""
#Function to find frequency of consecutive characters
def consecutive_frequency(text):
    result = {}
    count = 1

    for i in range(len(text) - 1):
        if text[i] == text[i + 1]:
            count += 1
        else:
            result[text[i]] = count
            count = 1

    result[text[-1]] = count

    print(result)

#Input string
text = "aabccddd"

#Function call
consecutive_frequency(text)