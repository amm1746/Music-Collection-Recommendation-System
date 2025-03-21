"""
Represents all the ways a user can search for songs

Author: Chelsea Malach
Filename: search_songs.py
Date: 3/21/2025
"""

def search_by_song(cursor, title, sort_type):
    args = ["%" + title.lower() + "%"]

    if sort_type.lower() == 'artist name':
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
        
        print(f"{'Song Name': <50} {'Artist':<50} {'Album':<45} {'Length':<10} {'Listen Count':<10}")
        print("-" * 193)

        for row in rows:
            song_name, artist_name, album_name, length, listen_count = row
            print(f"{song_name:<50} {artist_name:<50} {album_name:<45} {str(length):<20} {listen_count}")
        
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
        
        print(f"{'Song Name': <50} {'Artist':<50} {'Album':<45} {'Length':<20} {'Genre':<17} {'Listen Count'}")
        print("-" * 193)

        for row in rows:
            song_name, artist_name, album_name, genre, length, listen_count = row
            print(f"{song_name:<50} {artist_name:<50} {album_name:<45} {str(genre):<10} {str(length):<20} {listen_count}")
        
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
            
        print(f"{'Song Name': <50} {'Artist':<50} {'Album':<45} {'Release Date':<20}{'Length':<10} {'Listen Count'}")
        print("-" * 193)

        for row in rows:
            song_name, artist_name, album_name, release_date, length, listen_count = row
            print(f"{song_name:<50} {artist_name:<50} {album_name:<45} {str(release_date):<20} {str(length):<10} {listen_count}")
        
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
            
        print(f"{'Song Name': <50} {'Artist':<50} {'Album':<45} {'Release Date':<20}{'Length':<10} {'Listen Count'}")
        print("-" * 193)

        for row in rows:
            song_name, artist_name, album_name, release_date, length, listen_count = row
            print(f"{song_name:<50} {artist_name:<50} {album_name:<45} {str(release_date):<20} {str(length):<10} {listen_count}")
        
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
        
        print(f"{'Song Name': <50} {'Artist':<50} {'Album':<45} {'Length':<10} {'Listen Count'}")
        print("-" * 193)

        for row in rows:
            song_name, artist_name, album_name, length, listen_count = row
            print(f"{song_name:<50} {artist_name:<50} {album_name:<45} {str(length):<20} {listen_count}")
###########################################################################################################################
def search_by_artist(cursor, artist, sort_type):
    args = ["%" + artist.lower() + "%"]

    if sort_type.lower() == 'artist name':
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
        
        print(f"{'Song Name': <50} {'Artist':<50} {'Album':<45} {'Length':<10} {'Listen Count'}")
        print("-" * 193)

        for row in rows:
            song_name, artist_name, album_name, length, listen_count = row
            print(f"{song_name:<50} {artist_name:<50} {album_name:<45} {str(length):<20} {listen_count}")
        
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
        
        print(f"{'Song Name': <50} {'Artist':<50} {'Album':<45} {'Length':<10} {'Genre':<17} {'Listen Count'}")
        print("-" * 193)

        for row in rows:
            song_name, artist_name, album_name, genre, length, listen_count = row
            print(f"{song_name:<50} {artist_name:<50} {album_name:<45} {str(genre):<10} {str(length):<20} {listen_count}")
        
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
            
        print(f"{'Song Name': <50} {'Artist':<50} {'Album':<45} {'Release Date':<20}{'Length':<10} {'Listen Count'}")
        print("-" * 193)

        for row in rows:
            song_name, artist_name, album_name, release_date, length, listen_count = row
            print(f"{song_name:<50} {artist_name:<50} {album_name:<45} {str(release_date):<20} {str(length):<10} {listen_count}")
        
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
            
        print(f"{'Song Name': <50} {'Artist':<50} {'Album':<45} {'Release Date':<20}{'Length':<10} {'Listen Count'}")
        print("-" * 193)

        for row in rows:
            song_name, artist_name, album_name, release_date, length, listen_count = row
            print(f"{song_name:<50} {artist_name:<50} {album_name:<45} {str(release_date):<20} {str(length):<10} {listen_count}")
        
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
        
        print(f"{'Song Name': <50} {'Artist':<50} {'Album':<45} {'Length':<10} {'Listen Count'}")
        print("-" * 193)

        for row in rows:
            song_name, artist_name, album_name, length, listen_count = row
            print(f"{song_name:<50} {artist_name:<50} {album_name:<45} {str(length):<20} {listen_count}")

#################################################################################################################

def search_by_album(cursor, album, sort_type):
    args = ["%" + album.lower() + "%"]
    if sort_type.lower() == 'artist name':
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
        sql = """SELECT Song.title, Artist.artistname, Album.albumname, Song.length, g.genrename, COUNT(Listens.songID) AS listen_count
                 FROM Song
                 INNER JOIN album_contains ac ON Song.songid = ac.songid 
                 INNER JOIN Album ON ac.albumid = Album.albumid
                 INNER JOIN Artist_creates_song ON Song.songid = Artist_creates_song.songid
                 INNER JOIN Artist ON Artist_creates_song.artistid = Artist.artistid
                 INNER JOIN song_genre sg ON Song.songid = sg.songid
                 INNER JOIN genre g ON sg.genreid = g.genreid
                 LEFT JOIN Listens ON Song.songid = Listens.songid
                 WHERE LOWER(Album.albumname) LIKE %s
                 GROUP BY Song.title, Artist.artistname, Album.albumname, Song.length, g.genrename
                 ORDER BY g.genrename"""
        cursor.execute(sql, args)

        rows = cursor.fetchall()
        if not rows:
            print("\n No songs found matching this album.")
            return
        
        print(f"{'Song Name': <50} {'Artist':<50} {'Album':<45} {'Length':<10} {'Genre':<17} {'Listen Count'}")
        print("-" * 193)

        for row in rows:
            song_name, artist_name, album_name, genre, length, listen_count = row
            print(f"{song_name:<50} {artist_name:<50} {album_name:<45} {str(genre):<10} {str(length):<20} {listen_count}")
        
        return
    
    elif sort_type.lower() == 'year ascending':
        sql = """SELECT Song.title, Artist.artistname, Album.albumname, Song.releasedate, Song.length, COUNT(Listens.songID) AS listen_count
                 FROM Song
                 INNER JOIN album_contains ac ON Song.songid = ac.songid 
                 INNER JOIN Album ON ac.albumid = Album.albumid
                 INNER JOIN Artist_creates_song ON Song.songid = Artist_creates_song.songid
                 INNER JOIN Artist ON Artist_creates_song.artistid = Artist.artistid
                 LEFT JOIN Listens ON Song.songid = Listens.songid
                 WHERE LOWER(Album.albumname) LIKE %s
                 GROUP BY Song.title, Artist.artistname, Album.albumname, Song.length, Song.releasedate
                 ORDER BY Song.releasedate ASC"""
        cursor.execute(sql, args)
        rows = cursor.fetchall()
        if not rows:
            print("\n No songs found matching this album.")
            return
            
        print(f"{'Song Name': <50} {'Artist':<50} {'Album':<45} {'Release Date':<20}{'Length':<10} {'Listen Count'}")
        print("-" * 193)

        for row in rows:
            song_name, artist_name, album_name, release_date, length, listen_count = row
            print(f"{song_name:<50} {artist_name:<50} {album_name:<45} {str(release_date):<20} {str(length):<10} {listen_count}")

        return
    
    elif sort_type.lower() == 'year descending':
        sql = """SELECT Song.title, Artist.artistname, Album.albumname, Song.releasedate, Song.length, COUNT(Listens.songID) AS listen_count
                 FROM Song
                 INNER JOIN album_contains ac ON Song.songid = ac.songid 
                 INNER JOIN Album ON ac.albumid = Album.albumid
                 INNER JOIN Artist_creates_song ON Song.songid = Artist_creates_song.songid
                 INNER JOIN Artist ON Artist_creates_song.artistid = Artist.artistid
                 LEFT JOIN Listens ON Song.songid = Listens.songid
                 WHERE LOWER(Album.albumname) LIKE %s
                 GROUP BY Song.title, Artist.artistname, Album.albumname, Song.length, Song.releasedate
                 ORDER BY Song.releasedate DESC"""
        cursor.execute(sql, args)
        rows = cursor.fetchall()
        if not rows:
            print("\n No songs found matching this album.")
            return
            
        print(f"{'Song Name': <50} {'Artist':<50} {'Album':<45} {'Release Date':<20}{'Length':<10} {'Listen Count'}")
        print("-" * 193)

        for row in rows:
            song_name, artist_name, album_name, release_date, length, listen_count = row
            print(f"{song_name:<50} {artist_name:<50} {album_name:<45} {str(release_date):<20} {str(length):<10} {listen_count}")

        return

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
        
    print(f"{'Song Name': <50} {'Artist':<50} {'Album':<45} {'Length':<10} {'Listen Count'}")
    print("-" * 193)

    for row in rows:
        song_name, artist_name, album_name, length, listen_count = row
        print(f"{song_name:<50} {artist_name:<50} {album_name:<45} {str(length):<20} {listen_count}")

##################################################################################################################
def search_by_genre(cursor, genre, sort_type):
    args = ["%" + genre.lower() + "%"]

    if sort_type.lower() == 'artist name':
        sql = """SELECT Song.title, Artist.artistname, Album.albumname, g.genrename, Song.length, COUNT(Listens.songID) AS listen_count
                 FROM Song
                 INNER JOIN song_genre sg ON Song.songid = sg.songid  
                 INNER JOIN genre g ON sg.genreid = g.genreid
                 INNER JOIN Artist_creates_song ON Song.songid = Artist_creates_song.songid
                 INNER JOIN Artist ON Artist_creates_song.artistid = Artist.artistid
                 INNER JOIN album_contains ac ON Song.songid = ac.songid
                 INNER JOIN Album ON ac.albumid = Album.albumid
                 LEFT JOIN Listens ON Song.songid = Listens.songid
                 WHERE LOWER(g.genrename) LIKE %s
                 GROUP BY Song.title, Artist.artistname, Album.albumname, g.genrename, Song.length
                 ORDER BY Artist.artistname"""
        cursor.execute(sql, args)

    elif sort_type.lower() == 'genre':
        sql = """SELECT Song.title, Artist.artistname, Album.albumname, g.genrename, Song.length, COUNT(Listens.songID) AS listen_count
                 FROM Song
                 INNER JOIN song_genre sg ON Song.songid = sg.songid
                 INNER JOIN genre g ON sg.genreid = g.genreid  
                 INNER JOIN Artist_creates_song ON Song.songid = Artist_creates_song.songid
                 INNER JOIN Artist ON Artist_creates_song.artistid = Artist.artistid
                 INNER JOIN album_contains ac ON Song.songid = ac.songid
                 INNER JOIN Album ON ac.albumid = Album.albumid
                 LEFT JOIN Listens ON Song.songid = Listens.songid
                 WHERE LOWER(g.genrename) LIKE %s
                 GROUP BY Song.title, Artist.artistname, Album.albumname, g.genrename, Song.length
                 ORDER BY g.genrename"""
        cursor.execute(sql, args)

    elif sort_type.lower() == 'year ascending':
        sql = """SELECT Song.title, Artist.artistname, Album.albumname, g.genrename, Song.releasedate, Song.length, COUNT(Listens.songID) AS listen_count
                 FROM Song
                 INNER JOIN song_genre sg ON Song.songid = sg.songid
                 INNER JOIN genre g ON sg.genreid = g.genreid
                 INNER JOIN album_contains ac ON Song.songid = ac.songid 
                 INNER JOIN Album ON ac.albumid = Album.albumid
                 INNER JOIN Artist_creates_song ON Song.songid = Artist_creates_song.songid
                 INNER JOIN Artist ON Artist_creates_song.artistid = Artist.artistid
                 LEFT JOIN Listens ON Song.songid = Listens.songid
                 WHERE LOWER(g.genrename) LIKE %s
                 GROUP BY Song.title, Artist.artistname, Album.albumname, g.genrename, Song.length, Song.releasedate
                 ORDER BY Song.releasedate ASC"""
        cursor.execute(sql, args)
        rows = cursor.fetchall()
        if not rows:
            print("\n No songs found matching this genre.")
            return
            
        print(f"{'Song Name': <50} {'Artist':<35} {'Album':<35} {'Genre':<20} {'Release Date':<20}{'Length':<10} {'Listen Count'}")
        print("-" * 193)

        for row in rows:
            song_name, artist_name, album_name, genre, release_date, length, listen_count = row
            print(f"{song_name:<50} {artist_name:<35} {album_name:<35} {str(genre):<20} {str(release_date):<20} {str(length):<10} {listen_count}")

        return
    
    elif sort_type.lower() == 'year descending':
        sql = """SELECT Song.title, Artist.artistname, Album.albumname, g.genrename, Song.releasedate, Song.length, COUNT(Listens.songID) AS listen_count
                 FROM Song
                 INNER JOIN song_genre sg ON Song.songid = sg.songid
                 INNER JOIN genre g ON sg.genreid = g.genreid
                 INNER JOIN album_contains ac ON Song.songid = ac.songid 
                 INNER JOIN Album ON ac.albumid = Album.albumid
                 INNER JOIN Artist_creates_song ON Song.songid = Artist_creates_song.songid
                 INNER JOIN Artist ON Artist_creates_song.artistid = Artist.artistid
                 LEFT JOIN Listens ON Song.songid = Listens.songid
                 WHERE LOWER(g.genrename) LIKE %s
                 GROUP BY Song.title, Artist.artistname, Album.albumname, g.genrename, Song.length, Song.releasedate
                 ORDER BY Song.releasedate DESC"""
        cursor.execute(sql, args)
        rows = cursor.fetchall()
        if not rows:
            print("\n No songs found matching this genre.")
            return
            
        print(f"{'Song Name': <50} {'Artist':<35} {'Album':<35} {'Genre':<20} {'Release Date':<20}{'Length':<10} {'Listen Count'}")
        print("-" * 193)

        for row in rows:
            song_name, artist_name, album_name, genre, release_date, length, listen_count = row
            print(f"{song_name:<50} {artist_name:<35} {album_name:<35} {str(genre):<20} {str(release_date):<20} {str(length):<10} {listen_count}")

        return
    
    else:
        sql = """SELECT Song.title, Artist.artistname, Album.albumname, g.genrename, Song.length, COUNT(Listens.songID) AS listen_count
                 FROM Song
                 INNER JOIN song_genre sg ON Song.songid = sg.songid 
                 INNER JOIN genre g ON sg.genreid = g.genreid
                 INNER JOIN Artist_creates_song ON Song.songid = Artist_creates_song.songid
                 INNER JOIN Artist ON Artist_creates_song.artistid = Artist.artistid
                 INNER JOIN album_contains ac ON Song.songid = ac.songid
                 INNER JOIN Album ON ac.albumid = Album.albumid
                 LEFT JOIN Listens ON Song.songid = Listens.songid
                 WHERE LOWER(g.genrename) LIKE %s
                 GROUP BY Song.title, Artist.artistname, Album.albumname, g.genrename, Song.length
                 ORDER BY Song.title"""
        cursor.execute(sql, args)

    rows = cursor.fetchall()

    if not rows:
        print("\nNo songs found for this genre.")
        return

    print("\nSearch Results:")
    print(f"{'Song Name':<50} {'Artist':<50} {'Album':<45} {'Genre':<20} {'Length':<10} {'Listen Count'}")
    print("-" * 193)

    for row in rows:
        song_name, artist_name, album_name, genre, length, listen_count = row
        print(f"{song_name:<50} {artist_name:<50} {album_name:<45} {str(genre):<20} {str(length):<15} {listen_count}")




