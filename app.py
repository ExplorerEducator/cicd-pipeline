from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "bla bla bla student information.This is my second Jenkins project pipeline\n    "   
    

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)