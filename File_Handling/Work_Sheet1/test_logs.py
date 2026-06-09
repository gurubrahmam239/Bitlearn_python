
"""
Task 6: Unit Testing
Covers: Basic unit testing
Description: Write tests using a framework like unittest or pytest to validate the functionality of the previously developed scripts.
"""
#Unit test for log parser
import unittest

def get_severity(log):
    return log.split(" | ")[1]

class TestLog(unittest.TestCase):

    def test_error(self):
        log = "2025-06-06 | ERROR | Database failed"
        self.assertEqual(get_severity(log), "ERROR")

    def test_info(self):
        log = "2025-06-06 | INFO | Started"
        self.assertEqual(get_severity(log), "INFO")
if __name__ == "__main__":
    unittest.main()