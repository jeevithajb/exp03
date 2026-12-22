from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Hello Students! Running Container Build</h1>"

app.run(host="0.0.0.0", port=5000)
