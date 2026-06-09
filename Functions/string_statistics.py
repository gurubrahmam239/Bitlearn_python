
"""
Question: Write a function string_stats(s) that returns the number of vowels, consonants, and digits in the string s.
Sample data:
print(string_stats("Hello123"))
Expected output:
(2, 5, 3)
"""
#Function to count vowels, consonants, and digits
def string_stats(text):
    vowel_count = 0
    consonant_count = 0
    digit_count = 0
    vowels = "aeiouAEIOU"
    for ch in text:
        if ch.isdigit():
            digit_count += 1
        elif ch.isalpha():
            if ch in vowels:
                vowel_count += 1
            else:
                consonant_count += 1

    return vowel_count, consonant_count, digit_count

#Test case
print(string_stats("Hello123"))