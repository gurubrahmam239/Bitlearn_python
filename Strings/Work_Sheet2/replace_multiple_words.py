
"""
Replace Multiple Words at Once
Explanation: Simultaneously replace several different words in a string with new ones.
Input: String = "I like apples and bananas.", Replace: {"apples": "oranges", "bananas": "grapes"}
Expected Output: "I like oranges and grapes.
"""
#Function to replace multiple words
def replace_words(text, replacements):
    for old_word, new_word in replacements.items():
        text = text.replace(old_word, new_word)

    print(text)

#Input
text = "I like apples and bananas."
replacements = {
    "apples": "oranges",
    "bananas": "grapes"
}

#Function call
replace_words(text, replacements)