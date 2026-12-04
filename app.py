from flask import Flask
from database import create_table, get_games

app = Flask(__name__)
create_table()

@app.route("/")
def home():
    games = get_games()
    return str(games)

if __name__ == "__main__":
    app.run(debug=True)