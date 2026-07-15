from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "DevSecOps Lab"

if __name__ == "__main__":
    app.run()