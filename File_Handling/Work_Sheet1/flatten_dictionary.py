
"""
Task 11: Nested Data Structure Flattener
•	Concepts: Handling nested dictionaries/lists, recursion or iterative approaches, and data transformation using comprehensions.
•	Description:
Create a script that accepts a nested dictionary (for example, loaded from a JSON file) and flattens it into a single-level dictionary. Use a separator (like an underscore) to concatenate nested keys into new single keys.
•	Validation:
Use a sample nested structure to verify that the output dictionary correctly maps all nested values to single-level keys.
"""
#Flatten a nested dictionary

def flatten(data, parent_key=""):
    result = {}

    for key, value in data.items():

        new_key = parent_key + "_" + key if parent_key else key

        if isinstance(value, dict):
            result.update(flatten(value, new_key))
        else:
            result[new_key] = value

    return result


data = {
    "user": {
        "name": "Guru",
        "age": 22
    },
    "city": "Bangalore"
}

flat_data = flatten(data)

print(flat_data)