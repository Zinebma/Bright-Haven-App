import mysql.connector
from config import USER , PASSWORD, HOST
from mysql.connector import Error
import hashlib
from datetime import datetime
from functools import wraps

def _connect_to_db():
    try:
        conn = mysql.connector.connect(host=HOST, user=USER,
    password=PASSWORD, auth_plugin='mysql_native_password', database="Bright_Haven")
        return conn
    except Error as e:
        raise DatabaseConnectionError(f"Error connecting to MySQL database: {e}")


class UserAlreadyExistsError(Exception):
    pass

class UserNotFoundError(Exception):
    pass

class InvalidPasswordError(Exception):
    pass

class DatabaseConnectionError(Exception):
    pass

def db_login(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        with open ("logs/login.log", "a") as login:
            login.write(f"{datetime.now()}{func.__name__}\n")
        return func(*args, **kwargs)
    return wrapper

def safe_connect(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Error as e:
            raise DatabaseConnectionError(f"Database connection error: {e}")
    return wrapper

def hash_password(password):
    return hashlib.sha512(password.encode()).hexdigest()

@db_login
@safe_connect
def RegisterUser(username, password):
    conn = _connect_to_db()
    cursor = conn.cursor()
    hashed = hash_password(password)

    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    if cursor.fetchone():
        raise UserAlreadyExistsError(f"User {username} already exists")
    cursor.execute("INSERT INTO users (username, password_hash) VALUES (%s, %s)", (username, hashed))

    conn.commit()
    cursor.close()
    conn.close()
    return True

@db_login
@safe_connect
def LoginUser(username, password):
    conn = _connect_to_db()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
    user = cursor.fetchone()

    if not user:
        raise UserNotFoundError(f"User {username} not found")

    hashed = hash_password(password)
    if hashed != user["password_hash"]:
        raise InvalidPasswordError(f"Invalid password")

    cursor.close()
    conn.close()
    return user["user_id"]

if __name__ == "__main__":
