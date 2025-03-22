"""
Represents all the ways in which a user can modify a collection, 
and shows how songs and collections are marked as played.

Author: Borneil Gope
Filename: modify_collection.py
Date: 03/21/2025
"""


def add_song_to_collection(cursor, username, collection_id, song_id):
    """
    Given a collection ID and a song ID, we add the song into the user's collection

    Parameters:
        cursor (cursor): the cursor used to execute SQL queries
        username (str): the current user
        collection_id (int): the given collection ID
        song_id (int): the given song ID
    
    Returns:
        None
    """
    # Checks to see if the given collection exists
    cursor.execute("SELECT username FROM Collection WHERE collectionID = %s", (collection_id,))
    row = cursor.fetchone()
    if not row:
        print("Incorrect collection ID.")
        return

    # Checks to see if the collection belongs to the current user
    owner_of_collection = row[0]
    if owner_of_collection != username:
        print("You can only modify your own collection.")
        return

    # Checks to see if the given song exists
    cursor.execute("SELECT 1 FROM Song WHERE songID = %s", (song_id,))
    song_row = cursor.fetchone()
    if not song_row:
        print("Incorrect song ID.")
        return

    # Checks to see if the song is already in the collection
    cursor.execute("""
        SELECT 1
          FROM Collection_Contains
         WHERE collectionID = %s
           AND songID = %s
    """, (collection_id, song_id))
    dup_row = cursor.fetchone()
    if dup_row:
        print("Song is already in collection.")
        return

    # Inserts the song into the collection if all cases pass
    sql = """INSERT INTO Collection_Contains (collectionID, songID, dateAdded)
             VALUES (%s, %s, now()::date)"""
    cursor.execute(sql, (collection_id, song_id))
    print(f"Song {song_id} added to collection {collection_id}.")


def add_album_to_collection(cursor, username, collection_id, album_id):
    """
    Given a collection ID and an album ID, we add all the songs in the album into the user's collection

    Parameters:
        cursor (cursor): the cursor used to execute SQL queries
        username (str): the current user
        collection_id (int): the given collection ID
        album_id (int): the given album ID
    
    Returns:
        None
    """
    # Checks to see if the given collection exists
    cursor.execute("SELECT username FROM Collection WHERE collectionID = %s", (collection_id,))
    row = cursor.fetchone()
    if not row:
        print("Incorrect collection ID.")
        return

    # Checks to see if the collection belongs to the current user
    owner_of_collection = row[0]
    if owner_of_collection != username:
        print("You can only modify your own collection.")
        return

    # Checks to see if the given album exists
    cursor.execute("SELECT 1 FROM Album WHERE albumID = %s", (album_id,))
    album_row = cursor.fetchone()
    if not album_row:
        print("Incorrect album ID.")
        return

    cursor.execute("""
        SELECT songID
          FROM Album_Contains
         WHERE albumID = %s
    """, (album_id,))
    album_songs = cursor.fetchall()

    # Checks to see if album is empty
    if not album_songs:
        print(f"Album {album_id} has no songs, nothing to add.")
        return

    missing_song_ids = []
    for (s_id,) in album_songs:
        cursor.execute("""
            SELECT 1
              FROM Collection_Contains
             WHERE collectionID = %s
               AND songID = %s
        """, (collection_id, s_id))
        exists = cursor.fetchone()
        if not exists:
            missing_song_ids.append(s_id)

    # Checks to see if all songs in the album are already in the collection
    if not missing_song_ids:
        print("Album is already in collection.")
        return

    # Inserts all the songs from the album that are not already in the collection
    for s_id in missing_song_ids:
        cursor.execute("""
            INSERT INTO Collection_Contains (collectionID, songID, dateAdded)
            VALUES (%s, %s, now()::date)
        """, (collection_id, s_id))

    print(f"All songs from album {album_id} added to collection {collection_id}.")


def remove_song_from_collection(cursor, username, collection_id, song_id):
    """
    Given a collection ID and a song ID, we remove the song from the user's collection

    Parameters:
        cursor (cursor): the cursor used to execute SQL queries
        username (str): the current user
        collection_id (int): the given collection ID
        song_id (int): the given song ID
    
    Returns:
        None
    """
    # Checks to see if the given collection exists
    cursor.execute("SELECT username FROM Collection WHERE collectionID = %s", (collection_id,))
    row = cursor.fetchone()
    if not row:
        print("Incorrect collection ID.")
        return

    # Checks to see if the collection belongs to the current user
    owner_of_collection = row[0]
    if owner_of_collection != username:
        print("You can only modify your own collection.")
        return

    # Checks to see if the given song exists
    cursor.execute("SELECT 1 FROM Song WHERE songID = %s", (song_id,))
    song_row = cursor.fetchone()
    if not song_row:
        print("Incorrect song ID.")
        return

    # Checks if the song is not in the collection
    cursor.execute("""
        SELECT 1
          FROM Collection_Contains
         WHERE collectionID = %s
           AND songID = %s
    """, (collection_id, song_id))
    exists = cursor.fetchone()
    if not exists:
        print(f"Song {song_id} not found in collection {collection_id}.")
        return

    # Removes song from the collection if all cases pass
    sql = """DELETE FROM Collection_Contains
              WHERE collectionID = %s
                AND songID = %s"""
    cursor.execute(sql, (collection_id, song_id))
    print(f"Song {song_id} removed from collection {collection_id}.")


def remove_album_from_collection(cursor, username, collection_id, album_id):
    """
    Given a collection ID and an album ID, we remove all the songs in the album from the user's collection

    Parameters:
        cursor (cursor): the cursor used to execute SQL queries
        username (str): the current user
        collection_id (int): the given collection ID
        album_id (int): the given album ID
    
    Returns:
        None
    """
    # Checks to see if the given collection exists
    cursor.execute("SELECT username FROM Collection WHERE collectionID = %s", (collection_id,))
    row = cursor.fetchone()
    if not row:
        print("Incorrect collection ID.")
        return

    # Checks to see if the collection belongs to the current user
    owner_of_collection = row[0]
    if owner_of_collection != username:
        print("You can only modify your own collection.")
        return

    # Checks to see if the given album exists
    cursor.execute("SELECT 1 FROM Album WHERE albumID = %s", (album_id,))
    album_row = cursor.fetchone()
    if not album_row:
        print("Incorrect album ID.")
        return

    cursor.execute("""
        SELECT CC.songID
          FROM Collection_Contains CC
          JOIN Album_Contains AC ON CC.songID = AC.songID
         WHERE CC.collectionID = %s
           AND AC.albumID = %s
    """, (collection_id, album_id))
    overlapping_songs = cursor.fetchall()

    # Checks to see if album is empty (with respect to this collection)
    if not overlapping_songs:
        print("None of the album's songs are in this collection.")
        return

    # Deletes album of songs from the collection
    song_ids_list = [s_id for (s_id,) in overlapping_songs]
    print(str(song_ids_list))
    sql = """
        DELETE FROM Collection_Contains
         WHERE collectionID = %s
           AND songID = ANY(%s)
    """
    cursor.execute(sql, (collection_id, song_ids_list))
    print(f"Removed album {album_id}'s songs from collection {collection_id}.")


def rename_collection(cursor, username, collection_id, new_name):
    """
    Given a collection ID and a new name, we rename the user's collection using the new name

    Parameters:
        cursor (cursor): the cursor used to execute SQL queries
        username (str): the current user
        collection_id (int): the given collection ID
        new_name (str): the new name of the collection
    
    Returns:
        None
    """
    # Checks to see if the given collection exists
    cursor.execute("SELECT username FROM Collection WHERE collectionID = %s", (collection_id,))
    row = cursor.fetchone()
    if not row:
        print("Incorrect collection ID.")
        return

    # Checks to see if the collection belongs to the current user
    owner_of_collection = row[0]
    if owner_of_collection != username:
        print("You can only modify your own collection.")
        return

    # Renames collection if it exists
    sql = """UPDATE Collection
                SET collectionName = %s
              WHERE collectionID = %s"""
    cursor.execute(sql, (new_name, collection_id))
    print(f"Collection {collection_id} renamed to '{new_name}'.")


def delete_collection(cursor, username, collection_id):
    """
    Given a collection ID, we delete the user's collection

    Parameters:
        cursor (cursor): the cursor used to execute SQL queries
        username (str): the current user
        collection_id (int): the given collection ID
    
    Returns:
        None
    """
    # Checks to see if the given collection exists.
    cursor.execute("SELECT username FROM Collection WHERE collectionID = %s", (collection_id,))
    row = cursor.fetchone()
    if not row:
        print("Incorrect collection ID.")
        return

    # Checks to see if the collection belongs to the current user
    owner_of_collection = row[0]
    if owner_of_collection != username:
        print("You can only modify your own collection.")
        return

    # Deletes from collection_contains and collection if it exists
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
    # Checks to see if the given song exists
    cursor.execute("SELECT 1 FROM Song WHERE songID = %s", (song_id,))
    song_row = cursor.fetchone()
    if not song_row:
        print("Incorrect song ID.")
        return

    # Marks the song as played if it exists
    sql = """INSERT INTO Listens (username, songID, startTime, endTime)
             VALUES (%s, %s, CURRENT_TIMESTAMP,
                     CURRENT_TIMESTAMP + (SELECT length FROM Song WHERE songID = %s)::interval)"""
    cursor.execute(sql, (username, song_id, song_id))
    print(f"User {username} listened to song {song_id}.")


def listen_to_collection(cursor, username, collection_id):
    """
    Given a username and a collection ID, we create new rows in the Listens table, 
    which shows the songs in the collection the user listened to, along with their start and end times

    Parameters:
        cursor (cursor): the cursor used to execute SQL queries
        username (str): the username of the user
        collection_id (int): the given collection ID
    
    Returns:
        None
    """
    # Checks to see if the given collection exists
    cursor.execute("""
        SELECT username
          FROM Collection
         WHERE collectionID = %s
    """, (collection_id,))
    row = cursor.fetchone()
    if not row:
        print("Incorrect collection ID.")
        return

    # Checks to see if the collection belongs to the current user
    owner_of_collection = row[0]
    if owner_of_collection != username:
        print("You can only access (listen to) your own collections.")
        return

    cursor.execute("""
        SELECT 1
          FROM Collection_Contains
         WHERE collectionID = %s
         LIMIT 1
    """, (collection_id,))
    has_songs = cursor.fetchone()

    # Checks to see if the collection has no songs
    if not has_songs:
        print("Collection is empty. No songs to listen to.")
        return

    # Marks all the songs in the collection as played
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
     
     sql = """SELECT collectionID
              FROM collection
              WHERE username = %s AND collectionName = %s"""
     cursor.execute(sql, (username, collection_name))
     collection_id = cursor.fetchone()[0]
     sql = """
         INSERT INTO Collection_Contains(collectionID, songID, dateAdded)
         VALUES (%s, %s, now()::date)
         """
     
     for song_id in song_ids:
         cursor.execute(sql, (collection_id, song_id))
 
     print(f"Collection {collection_name} created by {username}.")

def list_collections(cursor, username):
    """
     Gets a user's collections (sorted by name) and shows collection name,
     the number of songs in each collection, and the total duration of each
     collection in minutes. 
 
     Parameters:
     cursor (cursor): the cursor used to execute SQL queries
     username (str): username of user accessing collections
 
     Returns:
         None
     """
    
    # Lists all user collections (EPOCH helps to convert length format to minutes)
    sql = """
        SELECT c.collectionName, 
        COUNT(cc.songID) AS song_count, 
        SUM(EXTRACT(EPOCH FROM s.length::INTERVAL) / 60) AS total_duration_minutes
        FROM Collection c
        LEFT JOIN Collection_Contains cc ON c.collectionID = cc.collectionID
        LEFT JOIN Song s ON cc.songID = s.songID
        WHERE c.username = %s
        GROUP BY c.collectionName
        ORDER BY c.collectionName ASC
         """
    
    cursor.execute(sql, (username,))
    collections = cursor.fetchall()

    if not collections:
        print(f"\n{username} has no collections.")
        return
    
    print("\nCollections by ", username)
    print("Collection Name | Songs | Total Duration (in mins)")
    print("-" * 50)

    for collection in collections:
        collection_name, song_count, total_duration = collection
        print(f"{collection_name: <30} {song_count:<10} {total_duration:<20.2f}")
