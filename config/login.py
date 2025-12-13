from .db_utils import (register_user, login_user, UserAlreadyExistsError, UserNotFoundError,
                      InvalidPasswordError, DatabaseConnectionError)

# User interaction for registration, login and logout

def register():
    print("\nRegister")
    username = input("Username: ")
    password = input("Password: ")

    try:
        register_user(username, password)
        print("User registered successfully")

    except UserAlreadyExistsError:
        print("Username already exist. Please try another username.")

    except DatabaseConnectionError as e:
        print("Database connection error", e)

def login():
    print("\nLogin")
    username = input("Username: ")
    password = input("Password: ")

    try:
        user_id = login_user(username, password)
        print("User login successful")
        return user_id

    except UserNotFoundError:
        print("Username not found.")
    except InvalidPasswordError:
        print("Invalid password.")
    except DatabaseConnectionError as e:
        print("Database connection error", e)

    return None

def logout():
    print("\nYou have successfully logged out\n")
    return None
