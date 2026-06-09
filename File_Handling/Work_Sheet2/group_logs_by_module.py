
"""
➔	Group Logs by Module
Using the output from Question 3, write a function that groups log entries by their module. 
For each module, output the count of log entries.
Challenge: Use dictionary comprehensions or iterative methods to build the grouped result.
"""
#Group logs by module

def group_by_module(logs):

    module_count = {}

    for log in logs:
        module = log["module"]

        if module in module_count:
            module_count[module] += 1
        else:
            module_count[module] = 1

    return module_count


logs = [
    {'timestamp': '10:00', 'log_level': 'INFO', 'module': 'Login', 'message': 'User logged in'},
    {'timestamp': '10:05', 'log_level': 'ERROR', 'module': 'Database', 'message': 'Connection failed'},
    {'timestamp': '10:10', 'log_level': 'WARNING', 'module': 'Memory', 'message': 'Low memory'},
    {'timestamp': '10:15', 'log_level': 'INFO', 'module': 'Login', 'message': 'User logout'}
]

print(group_by_module(logs))