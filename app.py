from flask import Flask
app = Flask(__name__)

@app.get("/")
def index():
    return "CSC256 environment is good!"

if __name__ == "__main__":
    app.run(debug=True)