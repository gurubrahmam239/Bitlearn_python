
"""
Python - Find missing and additional values in two lists
Story: You compared last week's and this week's homework lists. What's missing and what's new?
Sample Input:
old_hw = ["math", "science", "art"]
new_hw = ["math", "history", "science"]

Sample Output:
Missing: art
Additional: history
"""
#Function to find missing and additional values
def compare_lists(old_hw, new_hw):
    missing = set(old_hw) - set(new_hw)
    additional = set(new_hw) - set(old_hw)

    print("Missing:", *missing)
    print("Additional:", *additional)

#Input lists
old_hw = ["math", "science", "art"]
new_hw = ["math", "history", "science"]

#Function call
compare_lists(old_hw, new_hw)