
"""
11. Empty Desk Detective
You check a colleague's desk (dictionary) for items. If it's empty, print a clear message so you don't miss anything!
Input: desk = {}
Expected Output: Dictionary is empty!
"""
#Check if dictionary is empty
def check_desk():
    desk = {}
    if len(desk) == 0:
        print("Dictionary is empty!")
    else:
        print("Dictionary has items")
check_desk()