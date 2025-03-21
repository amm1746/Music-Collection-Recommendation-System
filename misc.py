"""
Miscellaneous database functions that do not fit better elsewhere.
"""

"""
Allows the current user to give a song a star rating to songs they have listened to.

Parameters:
    cursor (cursor): the cursor used to execute SQL queries
    username (str): the current user
    song_id (int): the given song ID
    rating (int): a rating between 1 and 5 inclusive

Returns:
    None
"""
from psycopg.errors import *

def rate_song(cursor, username, song_id, rating):
    sql = """SELECT 1 
             FROM listens
             WHERE username = %s AND songid = %s"""
    cursor.execute(sql, (username, song_id))
    listened_to_song = cursor.fetchone()

    if not listened_to_song:
        print("You may not rate a song that you haven't listened to.")
        return;
    try:
        sql = """SELECT 1
                 FROM rates
                 WHERE username = %s AND songid = %s"""
        cursor.execute(sql, (username, song_id))
        rated_song = cursor.fetchone()
        if rated_song:
            sql = """UPDATE rates
                     SET rating = %s
                     WHERE username = %s AND songid = %s"""
            cursor.execute(sql, (rating, username, song_id))
            print("Rating updated.")
        else:
            sql = """INSERT INTO rates (username, songid, rating)
                     VALUES (%s, %s, %s)"""
            cursor.execute(sql, (username, song_id, rating))
            print("Rating submitted.")
    except (InvalidTextRepresentation, NumericValueOutOfRange, CheckViolation):
        print("Your rating must be an integer from 1-5 (inclusive).")
    except Exception as e:
        print("Unexpected error rating song: "+repr(e))