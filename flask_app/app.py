from flask import Flask, render_template, request, redirect, session
from model import init_db, create_user, verify_user

app = Flask(__name__)
app.secret_key = "secretkey"

init_db()

@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if create_user(username, password) or verify_user(username, password):
            session["user"] = username
            return redirect("/")
        else:
            error = "Invalid credentials"
    return render_template("login.html", error=error)

@app.route("/")
def index():
    if "user" not in session:
        return redirect("/login")
    return render_template("index.html", user=session["user"])

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/login")

if __name__ == "__main__":
    app.run(debug=True)