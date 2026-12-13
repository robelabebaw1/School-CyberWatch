from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template(
        "index.html",
        failed_logins=3,
        incidents=2,
        risk="Medium"
    )

if __name__ == "__main__":
    app.run(debug=True)