
"""
Python program to find the difference between two lists
Story: What games do you want to play this week that you didn't play last week?
Sample Input:
last_week = ["hide", "seek", "tag"]
this_week = ["hide", "seek", "jump", "run"]
Sample Output:
["jump", "run"]
"""


#Function to find the difference between two lists
def list_difference(last_week, this_week):
    result = list(set(this_week) - set(last_week))
    print(result)

#Input lists
last_week = ["hide", "seek", "tag"]
this_week = ["hide", "seek", "jump", "run"]

#Function call
list_difference(last_week, this_week)
