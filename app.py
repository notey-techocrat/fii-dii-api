from flask import Flask, jsonify
import cloudscraper

app = Flask(__name__)

@app.route("/fii-dii")
def fii_dii():
    try:
        url = "https://www.nseindia.com/api/fiidiiTradeReact"

        scraper = cloudscraper.create_scraper()

        resp = scraper.get(url, timeout=15)

        if resp.status_code != 200:
            return jsonify({"error": f"HTTP {resp.status_code}"}), 500

        data = resp.json()

        if "data" not in data or len(data["data"]) == 0:
            return jsonify({"error": "No data received"}), 500

        latest = data["data"][0]

        return jsonify({
            "date": latest.get("date"),
            "fii": latest.get("fiiNet"),
            "dii": latest.get("diiNet")
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/")
def home():
    return "FII/DII API is running"
