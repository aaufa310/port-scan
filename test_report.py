import unittest

from report import count_ports, count_status

class TestReport(unittest.TestCase):
    def setUp(self):
        self.results = [
			{"port": 22, "status": "OPEN"},
			{"port": 80, "status": "CLOSED / UNREACHABLE"},
			{"port": 443, "status": "OPEN"},
		]
    
    def test_count_ports(self):
        self.assertEqual(count_ports(self.results), 3)
        
    def test_count_status(self):
        self.assertAlmostEqual(count_status(self.results), (2, 1))
        
if __name__ == "__main__": 
    unittest.main()
