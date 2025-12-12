from db_utils import (_connect_to_db, RegisterUser, LoginUser, UserAlreadyExistsError, UserNotFoundError,
                      InvalidPasswordError, DatabaseConnectionError)

def register():
    print("\nRegister")
    username = input("Username: ")
    password = input("Password: ")

    try:
        RegisterUser(username, password)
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
        user_id = LoginUser(username, password)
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

if __name__ == "__main__":
