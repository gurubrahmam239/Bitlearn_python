
"""
Python - Check if two lists have at-least one element common
Story: You and your friend want to see if you both like any of the same cartoons.
Sample Input:
my_favs = ["Tom", "Jerry", "Ben 10"]
friend_favs = ["Powerpuff", "Jerry", "Scooby"]
Sample Output:
Yes! "Jerry" is common.
Tip: Which set operation shows what you both like?
"""
#Function to check common elements between two lists
def common_cartoons(list1, list2):
    common = set(list1) & set(list2)

    if common:
        print('Yes!', list(common)[0], 'is common.')
    else:
        print("No common elements found.")

#Input lists
my_favs = ["Tom", "Jerry", "Ben 10"]
friend_favs = ["Powerpuff", "Jerry", "Scooby"]

#Function call
common_cartoons(my_favs, friend_favs)