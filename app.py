from flask import Flask, render_template
from database import create_table, get_games, get_matchup, add_game

app = Flask(__name__)
create_table()

@app.route("/")
def home():
    games = get_games()
    return render_template("index.html", games=games)

@app.route("/matchup/<player1>/<player2>")
def matchup(player1, player2):
    games = get_matchup(player1, player2)
    return render_template("matchup.html", player1=player1, player2=player2, games=games)

if __name__ == "__main__":
    app.run(debug=True)