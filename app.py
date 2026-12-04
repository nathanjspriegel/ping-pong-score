from flask import Flask, render_template, request, redirect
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

@app.route("/matchup/<player1>/<player2>/add", methods = ["POST"])
def add(player1, player2):
    score1 = int(request.form["score1"])
    score2 = int(request.form["score2"])

    if score1 > score2:
        winner = player1
        loser = player2
        winner_score = score1
        loser_score = score2
    else:
        winner = player2
        loser = player1
        winner_score = score2
        loser_score = score1
    
    add_game(winner, loser, winner_score, loser_score)

    return redirect(f"/matchup/{player1}/{player2}")


if __name__ == "__main__":
    app.run(debug=True)