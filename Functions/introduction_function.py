
"""
Question: Write a function introduction(name, country='India') that prints a message introducing the person and their country.
Sample data:
introduction("Sara")
introduction("Alex", "USA")
Expected output:
My name is Sara and I am from India.
My name is Alex and I am from USA.
"""
#Function to introduce a person
def introduction(person_name, country_name="India"):
    print(f"My name is {person_name} and I am from {country_name}.")

#Function calls
introduction("Sara")
introduction("Alex", "USA")