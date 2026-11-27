import unittest
from werkzeug.security import check_password_hash
from app.main import hash_password


class TestBasic(unittest.TestCase):
    def test_password_hashing(self):
        hashed = hash_password("secret-password")
        self.assertNotEqual(hashed, "secret-password")
        self.assertTrue(check_password_hash(hashed, "secret-password"))


if __name__ == "__main__":
    unittest.main()