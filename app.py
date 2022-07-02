from flask import Flask, render_template, request, flash

app = Flask(__name__)

app.secret_key='a'

@app.route("/", methods=["POST", "GET"])
def index():
    return render_template("index.html")

@app.route("/riemann", methods=["POST", "GET"])
def index():
    return render_template("riemann.html")
