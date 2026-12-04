import sqlite3
from datetime import date

DB_FILE = 'game_log.db'

def create_table():
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    sql_cmd = """CREATE TABLE IF NOT EXISTS game_log (
    id INTEGER PRIMARY KEY,
    winner TEXT NOT NULL,
    loser TEXT NOT NULL,
    winner_score INTEGER NOT NULL,
    loser_score INTEGER NOT NULL,
    game_date DATE NOT NULL
    )
    """
    cursor.execute(sql_cmd)

    connection.commit()
    connection.close()

def add_game(winner, loser, winner_score, loser_score):
    if winner_score <= loser_score:
        raise ValueError("Winner's score must be greater than loser's score.")
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()
    
    game_date = date.today().isoformat()

    cursor.execute("INSERT INTO game_log (winner, loser, winner_score, loser_score, game_date) VALUES (?, ?, ?, ?, ?)", 
                   (winner, loser, winner_score, loser_score, game_date))
    connection.commit()
    connection.close()

def del_game(game_id):
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    cursor.execute("DELETE FROM game_log WHERE id = ?", (game_id,))
    connection.commit()
    connection.close()

    if cursor.rowcount == 0:
        raise ValueError("No game log with corresponding id")

def get_games():
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM game_log ORDER BY game_date DESC, id DESC")
    games = cursor.fetchall()

    connection.close()

    return games

def get_matchup(player1, player2):
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    cursor.execute("""
                    SELECT * FROM game_log 
                    WHERE (winner = ? AND loser = ?) OR (winner = ? AND loser = ?)
                    ORDER BY game_date DESC, id DESC
                    """, (player1, player2, player2, player1))
    matchup = cursor.fetchall()

    connection.close()

    return matchup


