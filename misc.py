"""
Miscellaneous database functions that do not fit better elsewhere.
"""
from psycopg.errors import *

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
def rate_song(cursor, username, song_id, rating):
    sql = """SELECT 1 
             FROM listens
             WHERE username = %s AND songid = %s"""
    cursor.execute(sql, (username, song_id))
    listened_to_song = cursor.fetchone()

    if not listened_to_song:
        print("You may not rate a song that you haven't listened to.")
        return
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

def view_profile(cursor, username):
    try:
        collections_sql = """SELECT COUNT(*) 
                             FROM collection 
                             WHERE username = %s"""
        cursor.execute(collections_sql, (username,))
        collection_count = cursor.fetchone()[0]

        following_sql = """SELECT COUNT(*) 
                           FROM following 
                           WHERE username1 = %s"""
        cursor.execute(following_sql, (username,))
        following_count = cursor.fetchone()[0]

        followers_sql = """SELECT COUNT(*) 
                           FROM following 
                           WHERE username2 = %s"""
        cursor.execute(followers_sql, (username,))
        followers_count = cursor.fetchone()[0]

        top_artists_listens_sql = """SELECT artistname, listen_count FROM (
                                SELECT DISTINCT ON (Artist.artistid) Artist.artistname, COUNT(Listens.songID) AS listen_count
                                FROM Artist
                                INNER JOIN Artist_creates_song ON Artist.artistid = Artist_creates_song.artistid
                                INNER JOIN Song ON Artist_creates_song.songid = Song.songid
                                INNER JOIN Listens ON %s = Listens.username AND Song.songid = Listens.songid
                                GROUP BY Artist.artistname, Artist.artistid) AS T
                            ORDER BY listen_count DESC
                            LIMIT 10
                            """
        cursor.execute(top_artists_listens_sql, (username,))
        top_artists_listens = cursor.fetchall()
        top_artists_collections_sql = """SELECT artistname, collection_count FROM (
                                SELECT DISTINCT ON (Artist.artistid) Artist.artistname, COUNT(Collection_contains.songID) AS collection_count
                                FROM Artist
                                INNER JOIN Artist_creates_song ON Artist.artistid = Artist_creates_song.artistid
                                INNER JOIN Song ON Artist_creates_song.songid = Song.songid
                                INNER JOIN Collection_contains ON Song.songid = Collection_contains.songid
                                INNER JOIN Collection ON Collection_contains.collectionid = Collection.collectionid
                                WHERE Collection.username = %s
                                GROUP BY Artist.artistname, Artist.artistid) AS T
                            ORDER BY collection_count DESC
                            LIMIT 10
                            """
        cursor.execute(top_artists_collections_sql, (username,))
        top_artists_collections = cursor.fetchall()

        print(f"\n{username}'s Profile:")
        print(f"--------------------------")
        print(f"Number of collections: {collection_count}")
        print(f"Following {following_count} users")
        print(f"Followed by {followers_count} users")
        print(f"Top artists by listen count: ")
        i = 1
        for artist in top_artists_listens:
            artistname, listens = artist
            print(f"#{i} Top Artist: {artistname} with {listens} listens.")
            i += 1
        print(f"Top artists by songs added to collections: ")
        i = 1
        for artist in top_artists_collections:
            artistname = artist
            print(f"#{i} Top Artist: {artistname}")
            i += 1
        print(f"--------------------------\n")
    except Exception as e:
        print("Error viewing profile: " + repr(e))