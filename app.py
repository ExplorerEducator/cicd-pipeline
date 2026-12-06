from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Good morning today is Sunday!!! hi Hello World, Today is Sundayyyyyyyyyyyyyyyyyyyyyyy!!!!!!!!!!!!!!! to the Student Management System\n This works fine!!! This is a simple Flask application for managing student information.This is my second Jenkins project pipeline\n    "   
    

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)