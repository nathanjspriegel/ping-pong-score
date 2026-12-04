from flask import Flask, render_template
from database import create_table, get_games

app = Flask(__name__)
create_table()

@app.route("/")
def home():
    games = get_games()
    return render_template("index.html", games=games)

if __name__ == "__main__":
    app.run(debug=True)