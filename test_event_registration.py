import unittest
from event_registration import register_event

class TestEventRegistration(unittest.TestCase):

    def test_successful_registration(self):
        result = register_event("Varsh", 10)
        self.assertEqual(result, "Varsh registered successfully")

    def test_no_seats(self):
        result = register_event("Varsh", 0)
        self.assertEqual(result, "No seats available")

if __name__ == "__main__":
    unittest.main()
