import mysql.connector
from config.configure import USER , PASSWORD, HOST
from mysql.connector import Error
import hashlib
import os
from datetime import datetime
from functools import wraps

# Connecting to the MySQL database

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

# User authentication - register and login
# This function logs the login and registration attempts to logs file.
def db_login(func):
    @wraps(func)
    def wrapper(*args, **kwargs):

        log_dir = os.path.join(os.path.dirname(__file__), "../logs")
        log_dir = os.path.normpath(log_dir)
        os.makedirs(log_dir, exist_ok=True)

        log_file = os.path.join(log_dir, "user.log")

        with open (log_file, "a") as login:
            login.write(f"{datetime.now()} - {func.__name__}\n")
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
def register_user(username, password):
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
def login_user(username, password):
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

# The below functions will be connected to the activity_recommender table

@safe_connect
def save_activity (user_id, activity_type, activity, favourite=False):
    conn = _connect_to_db()
    cursor = conn.cursor()

    cursor.execute("INSERT INTO activity_recommender (user_id, activity_type, activity, favourite) VALUES (%s, %s, %s, %s)", (user_id, activity_type, activity, favourite))

    conn.commit()
    cursor.close()
    conn.close()
    return True

@safe_connect
def get_user_activities(user_id):
    conn = _connect_to_db()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT activity_id, activity_type, activity, timestamp FROM activity_recommender WHERE user_id = %s ORDER BY timestamp DESC", (user_id,))
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows

@safe_connect
def get_favourite_activities(user_id):
    conn = _connect_to_db()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT activity_id, activity_type, activity, favourite, timestamp FROM activity_recommender WHERE user_id = %s AND favourite = TRUE ORDER BY timestamp DESC", (user_id,))
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows

# This function saves mood rating and keywords for the user

@safe_connect
def save_mood_log (user_id, mood_rating, keywords=None):
    conn = _connect_to_db()
    cursor = conn.cursor()

    cursor.execute("INSERT INTO mood_logs (user_id, mood_rating, keywords) VALUES (%s, %s, %s)", (user_id, mood_rating, keywords))
    conn.commit()
    cursor.close()
    conn.close()
    return True

# This function retrieves all mood logs for the user by date order

@safe_connect
def get_user_mood_logs(user_id):
    conn = _connect_to_db()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT mood_rating, keywords, timestamp FROM mood_logs WHERE user_id = %s ORDER BY timestamp ASC", (user_id,))
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows
