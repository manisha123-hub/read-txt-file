from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    with open("data.txt", "r") as file:
        content = file.read()

    return render_template("index.html", data=content)

if __name__ == "__main__":
    app.run(debug=True)