
"""
3. Change Dictionaries
Updating dictionary values is needed when data changes during runtime.
Update the age of 'Anil' from 21 to 22 in this dictionary: ages = {'Anil': 21, 'Sunita': 20}.
Change multiple values at once in the dictionary: info = {'a': 10, 'b': 20} so that both 'a' and 'b' become 100.
Increase every salary in salaries = {'A': 20000, 'B': 30000} by 10%.
Sample Output: {'A': 22000.0, 'B': 33000.0}
Assign a value to a key that doesn't exist (e.g., add 'C': 25000 to salaries). What happens?
"""
#Change Dictionaries Using Functions
#1. Update Anil's age
def update_age():
    ages = {'Anil': 21, 'Sunita': 20}
    ages['Anil'] = 22
    print("Updated Ages:")
    print(ages)
#2. Change multiple values
def update_multiple():
    info = {'a': 10, 'b': 20}
    info['a'] = 100
    info['b'] = 100
    print("\nUpdated Info:")
    print(info)
#3. Increase salaries by 10%
def increase_salary():
    salaries = {'A': 20000, 'B': 30000}

    for key in salaries:
        salaries[key] = salaries[key] * 1.10

    print("\nUpdated Salaries:")
    print(salaries)
#4. Add a new key
def add_new_employee():
    salaries = {'A': 20000, 'B': 30000}
    salaries['C'] = 25000
    print("\nAfter Adding New Key:")
    print(salaries)
#Function Calls
update_age()
update_multiple()
increase_salary()
add_new_employee()