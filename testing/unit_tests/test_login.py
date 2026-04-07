import unittest
from config.db_utils import (register_user, login_user, UserAlreadyExistsError, UserNotFoundError, InvalidPasswordError)
from config.login import logout

class TestAuthenticationWithSQL(unittest.TestCase):
# The user is connected to the SQL file Bright_Haven_Test_Users
    USERNAME = "Bright_Haven_Test_Users"
    PASSWORD = "Mypassword123!"

# Testing registration
# Registering the user again would raise the UserAlreadyExistsError
def test_register_duplicate_user(self):
    with self.assertRaises(UserAlreadyExistsError): register_user(self.USERNAME, self.PASSWORD)

# Logging in with the correct username and password will be successful
def test_login_successful(self):
    user_id = login_user(self.USERNAME, self.PASSWORD)
    self.assertIsInstance(user_id)

# Login will fail if the password is incorrect
def test_login_wrong_password(self):
    with self.assertRaises(InvalidPasswordError): login_user(self.USERNAME, "wrong_password!")

# Login will fail if user is not found in SQL data
def test_login_user_not_found(self):
    with self.assertRaises(UserNotFoundError): login_user("user_not_found", "password!")

# Logout will return None
def test_logout(self):
    self.assertIsNone(logout())

if __name__ == '__main__':
    unittest.main()
