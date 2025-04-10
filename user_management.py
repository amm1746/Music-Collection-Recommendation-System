"""
Handles logging in users and creating new users.
"""
import binascii
import hashlib

def hash_password(password, salt):
    """Hash a password with a given salt (username in this case)"""
    # Combine salt and password
    salted_password = salt.encode() + password.encode()
    # sha256 algorithm at 100,000 iterations
    hashed = hashlib.pbkdf2_hmac('sha256', salted_password, salt.encode(), 100000)
    # Return as hexadecimal string for storage
    return binascii.hexlify(hashed).decode()


def verify_password(stored_hash, provided_password, salt):
    """Verify a stored password against one provided by user"""
    hashed_attempt = hash_password(provided_password, salt)
    return hashed_attempt == stored_hash


def log_in_user(cursor, username, password):
    sql = """SELECT username, password 
             FROM users
             WHERE username = %s"""
    cursor.execute(sql, (username,))
    user_data = cursor.fetchone()

    if user_data is None:
        print("Incorrect username or password.")
        return None

    stored_username, stored_hash = user_data

    if not verify_password(stored_hash, password, username):
        print("Incorrect username or password.")
        return None

    print(f"Welcome {username}!")
    sql = """UPDATE users
                 SET lastaccessdate = now()
                 WHERE username = %s"""
    cursor.execute(sql, (username,))
    return username


def sign_up_user(cursor, username, email):
    firstname = input("First name: ")
    lastname = input("Last name: ")

    while True:
        password = input("Password: ")
        confirm_password = input("Confirm Password: ")
        if password != confirm_password:
            print("Passwords don't match! Try again.")
            continue
        if len(password) < 8:
            print("Password must be at least 8 characters long.")
            continue
        break

    hashed_password = hash_password(password, username)
    sql = """INSERT INTO users (username, password, email, firstname, lastname, creationdate, lastaccessdate)
             VALUES (%s, %s, %s, %s, %s, now(), now())"""
    cursor.execute(sql, (username, hashed_password, email, firstname, lastname))
    print("Account created. Please log in.")


def username_available(cursor, username):
    sql = """SELECT username 
             FROM users
             WHERE username = %s"""
    cursor.execute(sql, (username,))
    fetched_user = cursor.fetchone()
    if fetched_user is not None:
        print("Username is already in use.")
        return False
    return True

def email_available(cursor, email):
    sql = """SELECT email 
             FROM users
             WHERE email = %s"""
    cursor.execute(sql, (email,))
    fetched_email = cursor.fetchone()
    if fetched_email is not None:
        print("Email is already in use.")
        return False
    return True