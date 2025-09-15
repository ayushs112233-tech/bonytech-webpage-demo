from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to Bony Tech Demo!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=False)
