
"""
Remove After a Substring
Explanation: Remove everything after a given substring in a string.
Input: String = "abcdeFGhiJK", Substring = "FG"
Expected Output: "abcdeFG"
"""
#Function to remove everything after a substring
def remove_after_substring(text, sub):
    pos = text.find(sub)

    if pos != -1:
        print(text[:pos + len(sub)])
    else:
        print(text)

#Input
text = "abcdeFGhiJK"
sub = "FG"

#Function call
remove_after_substring(text, sub)