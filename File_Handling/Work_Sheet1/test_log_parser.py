
"""
10.	Basic Unit Testing (Optional)
•	Concepts: Using Python’s unittest or pytest modules to write and run test cases. 
•	Task: 
•	Write unit tests for one or more of the functions developed (e.g., log parsing or regex matching). 
•	Validation: Ensure that all tests pass when the functions are correct and that failures are appropriately flagged when introducing errors. 
"""
import unittest

def parse_log(line):
    parts = line.split(" | ")
    return parts[0], parts[1], parts[2]

class TestLogParser(unittest.TestCase):

    def test_log(self):
        log = "2025-06-06 | ERROR | Database failed"

        time, level, msg = parse_log(log)

        self.assertEqual(time, "2025-06-06")
        self.assertEqual(level, "ERROR")
        self.assertEqual(msg, "Database failed")

if __name__ == "__main__":
    unittest.main()