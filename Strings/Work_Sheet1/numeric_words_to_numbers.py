
"""
Convert Numeric Words to Actual Numbers
Explanation: Replace words like 'one', 'two' with their numeric equivalents.
Input: "I have one apple and two oranges."
Expected Output: "I have 1 apple and 2 oranges.
"""

#Function to convert numeric words to numbers
def words_to_numbers(text):
    numbers = {
        "zero": "0",
        "one": "1",
        "two": "2",
        "three": "3",
        "four": "4",
        "five": "5",
        "six": "6",
        "seven": "7",
        "eight": "8",
        "nine": "9"
    }

    words = text.split()

    for i in range(len(words)):
        word = words[i].lower().strip(".,!?")
        if word in numbers:
            words[i] = words[i].replace(word, numbers[word])

    print(" ".join(words))

#Input string
text = "I have one apple and two oranges."

#Function call
words_to_numbers(text)