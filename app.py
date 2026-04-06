from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route("/fii-dii")
def fii_dii():
    try:
        # Stable alternative dataset
        url = "https://api.allorigins.win/raw?url=https://www.moneycontrol.com/stocks/marketstats/fii_dii_activity/index.php"

        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        resp = requests.get(url, headers=headers, timeout=15)

        if resp.status_code != 200:
            return jsonify({"error": f"HTTP {resp.status_code}"}), 500

        html = resp.text

        # Extract values using simple parsing
        import re

        rows = re.findall(r"<tr.*?>(.*?)</tr>", html, re.DOTALL)

        if len(rows) < 2:
            return jsonify({"error": "No rows found"}), 500

        cols = re.findall(r"<td.*?>(.*?)</td>", rows[1])

        clean = lambda x: re.sub("<.*?>", "", x).strip()

        date = clean(cols[0])
        fii = clean(cols[2])
        dii = clean(cols[4])

        return jsonify({
            "date": date,
            "fii": fii,
            "dii": dii
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/")
def home():
    return "FII/DII API is running"
