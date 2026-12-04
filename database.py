import sqlite3

connection = sqlite3.connect('game_log.db')
cursor = connection.cursor()

sql_cmd = """CREATE TABLE IF NOT EXISTS game_log (
id INTEGER PRIMARY KEY,
winner TEXT NOT NULL,
loser TEXT NOT NULL,
winner_score INTEGER NOT NULL,
loser_score INTEGER NOT NULL,
date DATE NOT NULL
)
"""
cursor.execute(sql_cmd)

connection.commit()
connection.close()

