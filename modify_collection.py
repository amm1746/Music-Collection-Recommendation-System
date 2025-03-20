"""
Represents all the ways in which a user can modify a collection, 
and shows how songs and collections are marked as played.

Author: Borneil Gope
Filename: modify_collection.py
Date: 03/21/2025
"""


def add_song_to_collection(cursor, collection_id, song_id):
    """
    Given a collection ID and a song ID, we add the song into the user's collection

    Parameters:
        cursor (cursor): the cursor used to execute SQL queries
        collection_id (int): the given collection ID
        song_id (int): the given song ID
    
    Returns:
        None
    """
    sql = """INSERT INTO Collection_Contains (collectionID, songID)
             VALUES (%s, %s)"""
    cursor.execute(sql, (collection_id, song_id))
    print(f"Song {song_id} added to collection {collection_id}.")


def add_album_to_collection(cursor, collection_id, album_id):
    """
    Given a collection ID and an album ID, we add all the songs in the album into the user's collection

    Parameters:
        cursor (cursor): the cursor used to execute SQL queries
        collection_id (int): the given collection ID
        album_id (int): the given album ID
    
    Returns:
        None
    """
    sql = """INSERT INTO Collection_Contains (collectionID, songID)
             SELECT %s, AC.songID
               FROM Album_Contains AC
              WHERE AC.albumID = %s
          """
    cursor.execute(sql, (collection_id, album_id))
    print(f"All songs from album {album_id} added to collection {collection_id}.")


def remove_song_from_collection(cursor, collection_id, song_id):
    """
    Given a collection ID and a song ID, we remove the song from the user's collection

    Parameters:
        cursor (cursor): the cursor used to execute SQL queries
        collection_id (int): the given collection ID
        song_id (int): the given song ID
    
    Returns:
        None
    """
    sql = """DELETE FROM Collection_Contains
              WHERE collectionID = %s
                AND songID = %s"""
    cursor.execute(sql, (collection_id, song_id))
    print(f"Song {song_id} removed from collection {collection_id}.")


def remove_album_from_collection(cursor, collection_id, album_id):
    """
    Given a collection ID and an album ID, we remove all the songs in the album from the user's collection

    Parameters:
        cursor (cursor): the cursor used to execute SQL queries
        collection_id (int): the given collection ID
        album_id (int): the given album ID
    
    Returns:
        None
    """
    sql = """DELETE FROM Collection_Contains
              WHERE collectionID = %s
                AND songID IN (
                  SELECT AC.songID
                  FROM Album_Contains AC
                  WHERE AC.albumID = %s
              )"""
    cursor.execute(sql, (collection_id, album_id))
    print(f"All songs from album {album_id} removed from collection {collection_id}.")


def rename_collection(cursor, collection_id, new_name):
    """
    Given a collection ID and a new name, we rename the user's collection using the new name

    Parameters:
        cursor (cursor): the cursor used to execute SQL queries
        collection_id (int): the given collection ID
        new_name (str): the new name of the collection
    
    Returns:
        None
    """
    sql = """UPDATE Collection
                SET collectionName = %s
              WHERE collectionID = %s"""
    cursor.execute(sql, (new_name, collection_id))
    print(f"Collection {collection_id} renamed to '{new_name}'.")


def delete_collection(cursor, collection_id):
    """
    Given a collection ID, we delete the user's collection

    Parameters:
        cursor (cursor): the cursor used to execute SQL queries
        collection_id (int): the given collection ID
    
    Returns:
        None
    """
    sql_contains = """DELETE FROM Collection_Contains
                       WHERE collectionID = %s"""
    cursor.execute(sql_contains, (collection_id,))
    
    sql_coll = """DELETE FROM Collection
                   WHERE collectionID = %s"""
    cursor.execute(sql_coll, (collection_id,))
    
    print(f"Collection {collection_id} deleted.")


def listen_to_song(cursor, username, song_id):
    """
    Given a username and a song ID, we create a new row in the Listens table,
    which shows the song the user listented to, along with the start and end time

    Parameters:
        cursor (cursor): the cursor used to execute SQL queries
        username (str): the username of the user
        song_id (int): the given song ID
    
    Returns:
        None
    """
    sql = """INSERT INTO Listens (username, songID, startTime, endTime)
             VALUES (%s, %s, CURRENT_TIMESTAMP,
                     CURRENT_TIMESTAMP + (SELECT length FROM Song WHERE songID = %s)::interval)"""
    cursor.execute(sql, (username, song_id, song_id))
    print(f"User {username} listened to song {song_id}.")


def listen_to_collection(cursor, username, collection_id):
    """
    Given a username and a collection ID, we create new rows in the Listens table, 
    which shows the songs in the collection the user listented to, along with their start and end times

    Parameters:
        cursor (cursor): the cursor used to execute SQL queries
        username (str)): the username of the user
        collection_id (int): the given collection ID
    
    Returns:
        None
    """
    sql = """INSERT INTO Listens (username, songID, startTime, endTime)
             SELECT %s AS username,
                    cc.songID,
                    CURRENT_TIMESTAMP AS startTime,
                    CURRENT_TIMESTAMP + (s.length)::interval AS endTime
               FROM Collection_Contains cc
               JOIN Song s ON cc.songID = s.songID
              WHERE cc.collectionID = %s
          """
    cursor.execute(sql, (username, collection_id))
    print(f"User {username} listened to entire collection {collection_id}.")

def create_collection(cursor, username, collection_name, song_ids):
    """
    Creates a new collection for a user and adds songs to it. 

    Parameters:
    cursor (cursor): the cursor used to execute SQL queries
    username (str): username of user making collection 
    collection_name(str): name of the collection
    song_ids(list[int]): List of song IDS being added to collection

    Returns:
        None
    """
    cursor.execute("""
        INSERT INTO Collection(username, collectionName)
        VALUES(%s, %s)
        """, (username, collection_name))
    
    sql = """
        INSERT INTO Collection_Contains(collectionID, songID)
        SELECT collectionID, %s
        FROM Collection
        WHERE username = %s AND collectionName = %s
        """
    
    for song_id in song_ids:
        cursor.execute(sql, (song_id, username, collection_name))

    print(f"Collection {collection_name} created by {username}.")
    

    