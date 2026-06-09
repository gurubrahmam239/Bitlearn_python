
"""
30. Largest Subset of Anagram Words
Given a list of words, find the size of the largest subset where all are anagrams of each other.
Input: words = ['bat', 'tab', 'eat', 'tea', 'tan', 'nat']
Expected Output: 3
"""
#Find size of largest anagram group
def largest_anagram_subset():
    words = ['bat', 'tab', 'eat', 'tea', 'tan', 'nat']
    groups = {}
    for word in words:
        key = ''.join(sorted(word))
        if key not in groups:
            groups[key] = []
        groups[key].append(word)
    largest = 0
    for key in groups:
        if len(groups[key]) > largest:
            largest = len(groups[key])
    print(largest)
largest_anagram_subset()