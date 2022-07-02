from flask import Flask, render_template, request, flash

app = Flask(__name__)

app.secret_key='a'

@app.route("/")
def index():
    return render_template("index.html")
@app.route("/riemann")
def index():
    return render_template("riemann.html")
@app.route("/autorzy")
def index():
    return render_template("autorzy.html")