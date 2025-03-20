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

def search_by_album(cursor, album, sort_type):
    args = ["%" + album.lower() + "%"]
    if sort_type.lower() == 'artist':
        sql = """SELECT Song.title, Artist.artistname, Album.albumname, Song.length, COUNT(Listens.songID) AS listen_count
                 FROM Song
                 INNER JOIN album_contains ac ON Song.songid = ac.songid  
                 INNER JOIN Album ON ac.albumid = Album.albumid
                 INNER JOIN Artist_creates_song ON Song.songid = Artist_creates_song.songid
                 INNER JOIN Artist ON Artist_creates_song.artistid = Artist.artistid
                 LEFT JOIN Listens ON Song.songid = Listens.songid
                 WHERE LOWER(Album.albumname) LIKE %s
                 GROUP BY Song.title, Artist.artistname, Album.albumname, Song.length
                 ORDER BY Artist.artistname"""
        cursor.execute(sql, args)

    elif sort_type.lower() == 'genre':
        sql = """SELECT Song.title, Artist.artistname, Album.albumname, Song.length, COUNT(Listens.songID) AS listen_count
                 FROM Song
                 INNER JOIN album_contains ac ON Song.songid = ac.songid 
                 INNER JOIN Album ON ac.albumid = Album.albumid
                 INNER JOIN Artist_creates_song ON Song.songid = Artist_creates_song.songid
                 INNER JOIN Artist ON Artist_creates_song.artistid = Artist.artistid
                 INNER JOIN song_genre sg ON Song.songid = sg.songid
                 LEFT JOIN Listens ON Song.songid = Listens.songid
                 WHERE LOWER(Album.albumname) LIKE %s
                 GROUP BY Song.title, Artist.artistname, Album.albumname, Song.length, sg.genretype
                 ORDER BY sg.genretype"""
        cursor.execute(sql, args)

    else:  
        sql = """SELECT Song.title, Artist.artistname, Album.albumname, Song.length, COUNT(Listens.songID) AS listen_count
                 FROM Song
                 INNER JOIN album_contains ac ON Song.songid = ac.songid 
                 INNER JOIN Album ON ac.albumid = Album.albumid
                 INNER JOIN Artist_creates_song ON Song.songid = Artist_creates_song.songid
                 INNER JOIN Artist ON Artist_creates_song.artistid = Artist.artistid
                 LEFT JOIN Listens ON Song.songid = Listens.songid
                 WHERE LOWER(Album.albumname) LIKE %s
                 GROUP BY Song.title, Artist.artistname, Album.albumname, Song.length
                 ORDER BY Song.title"""
        cursor.execute(sql, args)

    rows = cursor.fetchall()
        
    if not rows:
        print("\n No songs found on this album.")
        return
        
    print(f"{'Song Name': <25} {'Artist':<20} {'Album':<20} {'Length':<10} {'Listen Count':<10}")
    print("-" * 80)

    for row in rows:
        song_name, artist_name, album_name, length, listen_count = row
        print(f"{song_name:<25} {artist_name:<20} {album_name:<20} {length:<10} {listen_count:<10}")


def search_by_genre(cursor, genre, sort_type):
    args = ["%" + genre.lower() + "%"]

    if sort_type.lower() == 'artist':
        sql = """SELECT Song.title, Artist.artistname, sg.genretype, Song.length, COUNT(Listens.songID) AS listen_count
                 FROM Song
                 INNER JOIN song_genre sg ON Song.songid = sg.songid  
                 INNER JOIN Artist_creates_song ON Song.songid = Artist_creates_song.songid
                 INNER JOIN Artist ON Artist_creates_song.artistid = Artist.artistid
                 LEFT JOIN Listens ON Song.songid = Listens.songid
                 WHERE LOWER(sg.genretype) LIKE %s
                 GROUP BY Song.title, Artist.artistname, sg.genretype, Song.length
                 ORDER BY Artist.artistname"""
        cursor.execute(sql, args)

    elif sort_type.lower() == 'genre':
        sql = """SELECT Song.title, Artist.artistname, sg.genretype, Song.length, COUNT(Listens.songID) AS listen_count
                 FROM Song
                 INNER JOIN song_genre sg ON Song.songid = sg.songid  
                 INNER JOIN Artist_creates_song ON Song.songid = Artist_creates_song.songid
                 INNER JOIN Artist ON Artist_creates_song.artistid = Artist.artistid
                 LEFT JOIN Listens ON Song.songid = Listens.songid
                 WHERE LOWER(sg.genretype) LIKE %s
                 GROUP BY Song.title, Artist.artistname, sg.genretype, Song.length
                 ORDER BY sg.genretype"""
        cursor.execute(sql, args)

    else:
        sql = """SELECT Song.title, Artist.artistname, sg.genretype, Song.length, COUNT(Listens.songID) AS listen_count
                 FROM Song
                 INNER JOIN song_genre sg ON Song.songid = sg.songid 
                 INNER JOIN Artist_creates_song ON Song.songid = Artist_creates_song.songid
                 INNER JOIN Artist ON Artist_creates_song.artistid = Artist.artistid
                 LEFT JOIN Listens ON Song.songid = Listens.songid
                 WHERE LOWER(sg.genretype) LIKE %s
                 GROUP BY Song.title, Artist.artistname, sg.genretype, Song.length
                 ORDER BY Song.title"""
        cursor.execute(sql, args)

    rows = cursor.fetchall()

    if not rows:
        print("\nNo songs found for this genre.")
        return

    print("\nSearch Results:")
    print(f"{'Song Name':<25} {'Artist':<20} {'Genre':<20} {'Length':<10} {'Listen Count':<10}")
    print("=" * 80)

    for row in rows:
        song_name, artist_name, genre, length, listen_count = row
        print(f"{song_name:<25} {artist_name:<20} {genre:<20} {length:<10} {listen_count:<10}")

    print("=" * 80)



