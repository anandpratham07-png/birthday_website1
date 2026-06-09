from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/gallery")
def gallery():
    return render_template("gallery.html")

@app.route("/reasons")
def reasons():
    return render_template("reasons.html")

@app.route("/cake")
def cake():
    return render_template("cake.html")

@app.route("/letter")
def letter():
    return render_template("letter.html")

if __name__ == "__main__":
    app.run(debug=True)