"""
Represents all the ways a user can search for songs

Author: Chelsea Malach
Filename: search_songs.py
Date: 3/21/2025
"""

def search_by_song(cursor, title, sort_type):
    args = ["%" + title.lower() + "%"]

    if sort_type.lower() == 'artist':
        sql = """SELECT Song.title, Artist.artistname, Album.albumname, Song.length, COUNT(Listens.songID) AS listen_count
                 FROM Song
                 INNER JOIN album_contains ac ON Song.songid = ac.songid  
                 INNER JOIN Album ON ac.albumid = Album.albumid
                 INNER JOIN Artist_creates_song ON Song.songid = Artist_creates_song.songid
                 INNER JOIN Artist ON Artist_creates_song.artistid = Artist.artistid
                 LEFT JOIN Listens ON Song.songid = Listens.songid
                 WHERE LOWER(Song.title) LIKE %s
                 GROUP BY Song.title, Artist.artistname, Album.albumname, Song.length
                 ORDER BY Artist.artistname"""
        cursor.execute(sql, args)
        rows = cursor.fetchall()
        if not rows:
            print("\n No songs found matching this title.")
            return
        
        print(f"{'Song Name': <25} {'Artist':<20} {'Album':<20} {'Length':<10} {'Listen Count':<10}")
        print("-" * 80)

        for row in rows:
            song_name, artist_name, album_name, length, listen_count = row
            print(f"{song_name:<25} {artist_name:<20} {album_name:<20} {length} {listen_count:<10}")
        
    elif sort_type.lower() == 'genre':
        sql = """SELECT Song.title, Artist.artistname, Album.albumname, Song.length, Genre.genrename, COUNT(Listens.songID) AS listen_count
                 FROM Song
                 INNER JOIN album_contains ac ON Song.songid = ac.songid 
                 INNER JOIN Album ON ac.albumid = Album.albumid
                 INNER JOIN Artist_creates_song ON Song.songid = Artist_creates_song.songid
                 INNER JOIN Artist ON Artist_creates_song.artistid = Artist.artistid
                 INNER JOIN song_genre sg ON Song.songid = sg.songid
                 INNER JOIN Genre ON sg.genreid = Genre.genreid
                 LEFT JOIN Listens ON Song.songid = Listens.songid
                 WHERE LOWER(Song.title) LIKE %s
                 GROUP BY Song.title, Artist.artistname, Album.albumname, Genre.genrename, Song.length
                 ORDER BY Genre.genrename"""
        cursor.execute(sql, args)
        rows = cursor.fetchall()
        if not rows:
            print("\n No songs found matching this title.")
            return
        
        print(f"{'Song Name': <25} {'Artist':<20} {'Album':<20} {'Genre':<20} {'Length':<10} {'Listen Count':<10}")
        print("-" * 80)

        for row in rows:
            song_name, artist_name, album_name, genre, length, listen_count = row
            print(f"{song_name:<25} {artist_name:<20} {album_name:<20} {genre} {length} {listen_count:<10}")
        
    elif sort_type.lower() == 'year ascending':
        sql = """SELECT Song.title, Artist.artistname, Album.albumname, Song.releasedate, Song.length, COUNT(Listens.songID) AS listen_count
                 FROM Song
                 INNER JOIN album_contains ac ON Song.songid = ac.songid 
                 INNER JOIN Album ON ac.albumid = Album.albumid
                 INNER JOIN Artist_creates_song ON Song.songid = Artist_creates_song.songid
                 INNER JOIN Artist ON Artist_creates_song.artistid = Artist.artistid
                 LEFT JOIN Listens ON Song.songid = Listens.songid
                 WHERE LOWER(Song.title) LIKE %s
                 GROUP BY Song.title, Artist.artistname, Album.albumname, Song.length, Song.releasedate
                 ORDER BY Song.releasedate ASC"""
        cursor.execute(sql, args)
        rows = cursor.fetchall()
        if not rows:
            print("\n No songs found matching this title.")
            return
            
        print(f"{'Song Name': <25} {'Artist':<20} {'Album':<20} {'Release Date':<20}{'Length':<10} {'Listen Count':<10}")
        print("-" * 80)

        for row in rows:
            song_name, artist_name, album_name, release_date, length, listen_count = row
            print(f"{song_name:<25} {artist_name:<20} {album_name:<20} {release_date} {length} {listen_count:<10}")
        
    elif sort_type.lower() == 'year descending':
        sql = """SELECT Song.title, Artist.artistname, Album.albumname, Song.releasedate, Song.length, COUNT(Listens.songID) AS listen_count
                 FROM Song
                 INNER JOIN album_contains ac ON Song.songid = ac.songid 
                 INNER JOIN Album ON ac.albumid = Album.albumid
                 INNER JOIN Artist_creates_song ON Song.songid = Artist_creates_song.songid
                 INNER JOIN Artist ON Artist_creates_song.artistid = Artist.artistid
                 LEFT JOIN Listens ON Song.songid = Listens.songid
                 WHERE LOWER(Song.title) LIKE %s
                 GROUP BY Song.title, Artist.artistname, Album.albumname, Song.length, Song.releasedate
                 ORDER BY Song.releasedate DESC"""
        cursor.execute(sql, args)
        rows = cursor.fetchall()
        if not rows:
            print("\n No songs found matching this title.")
            return
            
        print(f"{'Song Name': <25} {'Artist':<20} {'Album':<20} {'Release Date':<20}{'Length':<10} {'Listen Count':<10}")
        print("-" * 80)

        for row in rows:
            song_name, artist_name, album_name, release_date, length, listen_count = row
            print(f"{song_name:<25} {artist_name:<20} {album_name:<20} {release_date} {length} {listen_count:<10}")
        
    else:
        sql = """SELECT Song.title, Artist.artistname, Album.albumname, Song.length, COUNT(Listens.songID) AS listen_count
                 FROM Song
                 INNER JOIN album_contains ac ON Song.songid = ac.songid 
                 INNER JOIN Album ON ac.albumid = Album.albumid
                 INNER JOIN Artist_creates_song ON Song.songid = Artist_creates_song.songid
                 INNER JOIN Artist ON Artist_creates_song.artistid = Artist.artistid
                 LEFT JOIN Listens ON Song.songid = Listens.songid
                 WHERE LOWER(Song.title) LIKE %s
                 GROUP BY Song.title, Artist.artistname, Album.albumname, Song.length
                 ORDER BY Song.title"""
        cursor.execute(sql, args)
        rows = cursor.fetchall()
        if not rows:
            print("\n No songs found matching this title.")
            return
        
        print(f"{'Song Name': <25} {'Artist':<20} {'Album':<20} {'Length':<10} {'Listen Count':<10}")
        print("-" * 80)

        for row in rows:
            song_name, artist_name, album_name, length, listen_count = row
            print(f"{song_name:<25} {artist_name:<20} {album_name:<20} {length} {listen_count:<10}")

def search_by_artist(cursor, artist, sort_type):
    args = ["%" + artist.lower() + "%"]

    if sort_type.lower() == 'artist':
        sql = """SELECT Song.title, Artist.artistname, Album.albumname, Song.length, COUNT(Listens.songID) AS listen_count
                 FROM Song
                 INNER JOIN album_contains ac ON Song.songid = ac.songid  
                 INNER JOIN Album ON ac.albumid = Album.albumid
                 INNER JOIN Artist_creates_song ON Song.songid = Artist_creates_song.songid
                 INNER JOIN Artist ON Artist_creates_song.artistid = Artist.artistid
                 LEFT JOIN Listens ON Song.songid = Listens.songid
                 WHERE LOWER(Artist.artistname) LIKE %s
                 GROUP BY Song.title, Artist.artistname, Album.albumname, Song.length
                 ORDER BY Artist.artistname"""
        cursor.execute(sql, args)
        rows = cursor.fetchall()
        if not rows:
            print("\n No songs found matching this artist.")
            return
        
        print(f"{'Song Name': <25} {'Artist':<20} {'Album':<20} {'Length':<10} {'Listen Count':<10}")
        print("-" * 80)

        for row in rows:
            song_name, artist_name, album_name, length, listen_count = row
            print(f"{song_name:<25} {artist_name:<20} {album_name:<20} {length} {listen_count:<10}")
        
    elif sort_type.lower() == 'genre':
        sql = """SELECT Song.title, Artist.artistname, Album.albumname, Song.length, Genre.genrename, COUNT(Listens.songID) AS listen_count
                 FROM Song
                 INNER JOIN album_contains ac ON Song.songid = ac.songid 
                 INNER JOIN Album ON ac.albumid = Album.albumid
                 INNER JOIN Artist_creates_song ON Song.songid = Artist_creates_song.songid
                 INNER JOIN Artist ON Artist_creates_song.artistid = Artist.artistid
                 INNER JOIN song_genre sg ON Song.songid = sg.songid
                 INNER JOIN Genre ON sg.genreid = Genre.genreid
                 LEFT JOIN Listens ON Song.songid = Listens.songid
                 WHERE LOWER(Artist.artistname) LIKE %s
                 GROUP BY Song.title, Artist.artistname, Album.albumname, Genre.genrename, Song.length
                 ORDER BY Genre.genrename"""
        cursor.execute(sql, args)
        rows = cursor.fetchall()
        if not rows:
            print("\n No songs found matching this artist.")
            return
        
        print(f"{'Song Name': <25} {'Artist':<20} {'Album':<20} {'Genre':<20} {'Length':<10} {'Listen Count':<10}")
        print("-" * 80)

        for row in rows:
            song_name, artist_name, album_name, genre, length, listen_count = row
            print(f"{song_name:<25} {artist_name:<20} {album_name:<20} {genre} {length} {listen_count:<10}")
        
    elif sort_type.lower() == 'year ascending':
        sql = """SELECT Song.title, Artist.artistname, Album.albumname, Song.releasedate, Song.length, COUNT(Listens.songID) AS listen_count
                 FROM Song
                 INNER JOIN album_contains ac ON Song.songid = ac.songid 
                 INNER JOIN Album ON ac.albumid = Album.albumid
                 INNER JOIN Artist_creates_song ON Song.songid = Artist_creates_song.songid
                 INNER JOIN Artist ON Artist_creates_song.artistid = Artist.artistid
                 LEFT JOIN Listens ON Song.songid = Listens.songid
                 WHERE LOWER(Artist.artistname) LIKE %s
                 GROUP BY Song.title, Artist.artistname, Album.albumname, Song.length, Song.releasedate
                 ORDER BY Song.releasedate ASC"""
        cursor.execute(sql, args)
        rows = cursor.fetchall()
        if not rows:
            print("\n No songs found matching this artist.")
            return
            
        print(f"{'Song Name': <25} {'Artist':<20} {'Album':<20} {'Release Date':<20}{'Length':<10} {'Listen Count':<10}")
        print("-" * 80)

        for row in rows:
            song_name, artist_name, album_name, release_date, length, listen_count = row
            print(f"{song_name:<25} {artist_name:<20} {album_name:<20} {release_date} {length} {listen_count:<10}")
        
    elif sort_type.lower() == 'year descending':
        sql = """SELECT Song.title, Artist.artistname, Album.albumname, Song.releasedate, Song.length, COUNT(Listens.songID) AS listen_count
                 FROM Song
                 INNER JOIN album_contains ac ON Song.songid = ac.songid 
                 INNER JOIN Album ON ac.albumid = Album.albumid
                 INNER JOIN Artist_creates_song ON Song.songid = Artist_creates_song.songid
                 INNER JOIN Artist ON Artist_creates_song.artistid = Artist.artistid
                 LEFT JOIN Listens ON Song.songid = Listens.songid
                 WHERE LOWER(Artist.artistname) LIKE %s
                 GROUP BY Song.title, Artist.artistname, Album.albumname, Song.length, Song.releasedate
                 ORDER BY Song.releasedate DESC"""
        cursor.execute(sql, args)
        rows = cursor.fetchall()
        if not rows:
            print("\n No songs found matching this artist.")
            return
            
        print(f"{'Song Name': <25} {'Artist':<20} {'Album':<20} {'Release Date':<20}{'Length':<10} {'Listen Count':<10}")
        print("-" * 80)

        for row in rows:
            song_name, artist_name, album_name, release_date, length, listen_count = row
            print(f"{song_name:<25} {artist_name:<20} {album_name:<20} {release_date} {length} {listen_count:<10}")
        
    else:
        sql = """SELECT Song.title, Artist.artistname, Album.albumname, Song.length, COUNT(Listens.songID) AS listen_count
                 FROM Song
                 INNER JOIN album_contains ac ON Song.songid = ac.songid 
                 INNER JOIN Album ON ac.albumid = Album.albumid
                 INNER JOIN Artist_creates_song ON Song.songid = Artist_creates_song.songid
                 INNER JOIN Artist ON Artist_creates_song.artistid = Artist.artistid
                 LEFT JOIN Listens ON Song.songid = Listens.songid
                 WHERE LOWER(Artist.artistname) LIKE %s
                 GROUP BY Song.title, Artist.artistname, Album.albumname, Song.length
                 ORDER BY Song.title"""
        cursor.execute(sql, args)
        rows = cursor.fetchall()
        if not rows:
            print("\n No songs found matching this artist.")
            return
        
        print(f"{'Song Name': <25} {'Artist':<20} {'Album':<20} {'Length':<10} {'Listen Count':<10}")
        print("-" * 80)

        for row in rows:
            song_name, artist_name, album_name, length, listen_count = row
            print(f"{song_name:<25} {artist_name:<20} {album_name:<20} {length} {listen_count:<10}")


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
        print(f"{song_name:<25} {artist_name:<20} {album_name:<20} {length} {listen_count:<10}")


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
        print(f"{song_name:<25} {artist_name:<20} {genre:<20} {length} {listen_count:<10}")

    print("=" * 80)



