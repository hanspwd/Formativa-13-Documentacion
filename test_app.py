import unittest
from app import app


class TestApp(unittest.TestCase):
    def test_hello(self):
        cliente = app.test_client()
        r = cliente.get('/hello?name=TEST')
        self.assertEqual(r.status_code, 200)
        self.assertIn(b'Hello, TEST!', r.data)


if __name__ == '__main__':
    unittest.main()
