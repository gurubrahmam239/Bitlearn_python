
"""
Sort List of Dates Given as Strings
Explanation: Sort dates given as strings in chronological order.
Input: ["2021-05-21", "2019-01-12", "2020-12-15"]
Expected Output: ['2019-01-12', '2020-12-15', '2021-05-21']
"""
#Function to sort dates
def sort_dates(dates):
    print(sorted(dates))

#Input list of dates
dates = ["2021-05-21", "2019-01-12", "2020-12-15"]

#Function call
sort_dates(dates)