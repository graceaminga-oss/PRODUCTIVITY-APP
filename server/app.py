from flask import Flask
from server.config import db, migrate, bcrypt
from server import models

print("App is starting...")

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Secret key for Flask sessions
app.secret_key = "super-secret-key"

db.init_app(app)
migrate.init_app(app, db)
bcrypt.init_app(app)


@app.route("/")
def index():
    return {"message": "Productivity API is running!"}


if __name__ == "__main__":
    app.run(port=5555, debug=True)