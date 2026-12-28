import sqlite3

conn = sqlite3.connect('muziq.db')

cursor = conn.cursor()
cursor.execute('CREATE TABLE IF NOT EXISTS songs('
               'id INTEGER PRIMARY KEY, '
               'title TEXT, '
               'artist TEXT, '
               'preview_url TEXT)')

conn.commit()
conn.close()