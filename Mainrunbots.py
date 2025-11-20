import requests
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def test_binance_api():
    try:
        response = requests.get("https://api.binance.com/api/v3/exchangeInfo", timeout=10)
        response.raise_for_status()
        data = response.json()
        symbols = [s['symbol'] for s in data.get('symbols', [])][:5]  # First 5 trading pairs
        return jsonify({
            "status": "success",
            "message": "Connected to Binance API successfully.",
            "sample_symbols": symbols
        }), 200
    except requests.RequestException as e:
        return jsonify({
            "status": "error",
            "message": f"Failed to fetch Binance data: {e}"
        }), 500

if __name__ == "__main__":
    # Render expects the app to listen on all interfaces and port 8080
    app.run(host='0.0.0.0', port=8080)