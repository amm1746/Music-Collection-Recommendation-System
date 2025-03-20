"""
Represents all the ways a user can search for songs

Author: Chelsea Malach
Filename: search_songs.py
Date: 3/21/2025
"""

def search_by_song_name(cursor, title, sort_type):
    args = ["%" + title.lower() + "%"]
    if sort_type.lower() == 'artist':
        sql = """SELECT title FROM Song
                 INNER JOIN Artist_creates_song ON Song.songid = Artist_creates_song.songid
                 INNER JOIN Artist ON Artist_creates_song.artistid = Artist.artistid
                 WHERE LOWER(title) LIKE %s
                 ORDER BY Artist.artistname"""
        cursor.execute(sql, (args,))
        rows = cursor.fetchall()
        for row in rows:
            print(f"{row[0]}")

    elif sort_type.lower() == 'genre':
        sql = """SELECT title FROM Song
                 INNER JOIN song_genre sg ON Song.songid = sg.songid
                 WHERE LOWER(title) LIKE %s
                 ORDER BY sg.genretype
            """
        cursor.execute(sql, args)
        rows = cursor.fetchall()
        for row in rows:
            print(f"{row[0]}")

    else:
        sql = """SELECT title FROM Song
                 WHERE LOWER(title) LIKE %s
                 ORDER BY title"""
        cursor.execute(sql, args)
        rows = cursor.fetchall()
        #print(len(rows))
        for row in rows:
            print(f"{row[0]}")



