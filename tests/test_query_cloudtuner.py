import unittest
import requests

class TestMCPFunctionality(unittest.TestCase):
    def test_postman_request(self):
        url = 'https://dashboard.cloudtuner.ai/chat-agent/simple-query'
        response = requests.post(url, json={"query": "Hello"})
        self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()