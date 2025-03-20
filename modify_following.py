"""
Represents all the ways a user can modify their own following lists

Author: Chelsea Malach
Filename: modify_following.py
Date: 3/21/2025
"""
import psycopg.errors

def follow_user(cursor, username1, username2):
    """
    Given the current user's username and the username of the person they wish to follow, the
    second user will be added to the first user's following.

    Parameters:
        cursor (cursor): the cursor used to execute SQL queries
        username1 (text): the current user
        username2 (text): the user that is to be followed
    Returns:
        None
    """
    if username1 == username2:
        print("You cannot follow yourself!")
        return
    
    sql = """ INSERT INTO Following (username1, username2)
              VALUES (%s, %s)"""
    try:
        cursor.execute(sql, (username1, username2))
        print(f"User {username2} added to following.")
    except psycopg.errors.UniqueViolation:
        print(f"You are already following {username2}.")
    except psycopg.errors.ForeignKeyViolation:
        print(f"There is no user with the name {username2}.")

def unfollow_user(cursor, username1, username2):
    """
    Given the current user's username and the username of the person they wish to unfollow, the
    second user will be removed from the first user's following.

    Parameters:
        cursor (cursor): the cursor used to execute SQL queries
        username1 (text): the current user
        username2 (text): the user that is to be unfollowed
    Returns:
        None
    """
    sql = """ DELETE FROM Following
              WHERE username1 = %s
              AND username2 = %s"""
    cursor.execute(sql, (username1, username2))
    if cursor.rowcount == 0:
        print(f"You are not following anyone called {username2}.")
    else:
        print(f"User {username2} removed from following.")
    
def search_user_by_email(cursor, user2_email):
    """
        Given the desired email to search with, any username of a user with said email will
        be printed.

        Parameters:
            cursor (cursor): the cursor used to execute SQL queries
            user2_email (text): the email to be searched with
        Returns:
            None
    """
    sql = """SELECT username FROM Users
             WHERE email LIKE %s"""
    cursor.execute(sql, (user2_email,))
    rows = cursor.fetchall()
    if not rows:
        print(f"No user matching email {user2_email}.")
        return
    for row in rows:
        print(f"Found user {row[0]} matching email {user2_email}.")
