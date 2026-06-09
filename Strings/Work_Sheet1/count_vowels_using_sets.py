
"""
Count Vowels in a String Using Sets
Explanation: Find how many vowels (a, e, i, o, u) are in the string, using sets for efficiency.
Input: "education"
Expected Output: Vowels Count: 5
"""

#Function to count vowels
def count_vowels(text):
    vowels = {'a', 'e', 'i', 'o', 'u'}
    count = 0

    for ch in text.lower():
        if ch in vowels:
            count += 1

    print("Vowels Count:", count)

#Input string
text = "education"

#Function call
count_vowels(text)
