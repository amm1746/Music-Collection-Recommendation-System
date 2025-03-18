"""
Handles logging in users and creating new users.
"""

def log_in_user(cursor, username, password):
    sql = """SELECT username 
             FROM users
             WHERE username = %s AND password = %s"""
    cursor.execute(sql, (username, password))
    fetched_user = cursor.fetchone()

    if fetched_user is None:
        print("Incorrect username or password.")
        return None
    else:
        print(f"Welcome {username}!")
        sql = """UPDATE users
                 SET lastaccessdate = now()
                 WHERE username = %s"""
        cursor.execute(sql, (username,))
        return fetched_user[0]

def sign_up_user(cursor, username, email):
    firstname = input("First name: ")
    lastname = input("Last name: ")
    password = input("Password: ")
    sql = """INSERT INTO users (username, password, email, firstname, lastname, creationdate, lastaccessdate)
             VALUES (%s, %s, %s, %s, %s, now(), now())"""
    cursor.execute(sql, (username, password, email, firstname, lastname))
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