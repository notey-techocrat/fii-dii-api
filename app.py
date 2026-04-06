from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route("/fii-dii")
def fii_dii():
    url = "https://www.nseindia.com/api/fiidiiTradeReact"

    headers = {
        "User-Agent": "Mozilla/5.0",
        "Accept": "application/json",
        "Referer": "https://www.nseindia.com/"
    }

    session = requests.Session()
    session.headers.update(headers)

    session.get("https://www.nseindia.com", timeout=10)
    resp = session.get(url, timeout=15)

    data = resp.json()
    latest = data["data"][0]

    return jsonify({
        "date": latest["date"],
        "fii": latest["fiiNet"],
        "dii": latest["diiNet"]
    })

@app.route("/")
def home():
    return "FII/DII API is running"