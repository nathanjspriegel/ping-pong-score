from flask import Flask, render_template, request, redirect, flash
from database import create_table, get_games, get_matchup_games, add_game

app = Flask(__name__)
app.secret_key = "testing"

create_table()

@app.route("/")
def home():
    games = get_games()
    return render_template("index.html", games=games)

@app.route("/matchup/<player1>/<player2>")
def matchup(player1, player2):
    games = get_matchup_games(player1, player2)
    return render_template("matchup.html", player1=player1, player2=player2, games=games)

@app.route("/matchup/<player1>/<player2>/add", methods = ["POST", "GET"])
def add(player1, player2):
    if request.method == "GET":
        return render_template("add_game.html", player1=player1, player2=player2)

    try:
        score1 = int(request.form["score1"])
        score2 = int(request.form["score2"])
    except ValueError:
        flash("Not a valid number!", category="error")
        return redirect(f"/matchup/{player1}/{player2}/add")

    if score1 > score2:
        winner = player1
        loser = player2
        winner_score = score1
        loser_score = score2
    elif score2 > score1:
        winner = player2
        loser = player1
        winner_score = score2
        loser_score = score1
    else:
        flash("Games can't end in a tie!", category="error")
        return redirect(f"/matchup/{player1}/{player2}/add")
    
    add_game(winner, loser, winner_score, loser_score)

    return redirect(f"/matchup/{player1}/{player2}")


if __name__ == "__main__":
    app.run(debug=True)