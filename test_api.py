import unittest
import json
from main import app

class TestBankAPI(unittest.TestCase):
    
    def setUp(self):
        self.app = app.test_client()
    
    def test_get_all_banks(self):
        response = self.app.get('/banks')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIsInstance(data, list)
    
    def test_get_branches_valid_bank(self):
        response = self.app.get('/branches/STATE BANK OF INDIA')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIsInstance(data, list)
    
    def test_get_branch_invalid_ifsc(self):
        response = self.app.get('/branch/INVALID123')
        self.assertEqual(response.status_code, 404)
    
    def test_get_branches_invalid_bank(self):
        response = self.app.get('/branches/NONEXISTENTBANK')
        self.assertEqual(response.status_code, 404)

if __name__ == '__main__':
    unittest.main()