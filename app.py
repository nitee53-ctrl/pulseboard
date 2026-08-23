from flask import Flask, jsonify, render_template, request

from data_source import get_history, get_symbols

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("home.html")


@app.get("/api/symbols")
def symbols():
    return jsonify(get_symbols())


@app.get("/api/history")
def history():
    symbol = request.args.get("symbol", "RELIANCE.NS")
    interval = request.args.get("interval", "1d")
    period = request.args.get("period", "6mo")
    try:
        return jsonify(get_history(symbol, interval, period))
    except ValueError as error:
        return jsonify({"error": str(error)}), 400
    except Exception:
        return jsonify({"error": "Market data is temporarily unavailable."}), 502


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)
