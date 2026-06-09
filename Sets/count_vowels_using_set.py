
"""
Python program to count number of vowels using sets in given string
Story: You want to count the vowels in your secret code message.
Sample Input:
msg = "hello world"
Sample Output:
3
"""

#Function to count vowels using a set
def count_vowels(text):
    vowels = {'a', 'e', 'i', 'o', 'u'}
    count = 0

    for ch in text.lower():
        if ch in vowels:
            count += 1

    print(count)

#Input string
msg = "hello worlcount_vowels_using_set.pyd"

#Function call
count_vowels(msg)