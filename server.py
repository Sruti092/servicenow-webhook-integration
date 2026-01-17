from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json(silent=True) or {}

    print("\n" + "="*60)
    print("📩 SNOW webhook hit at:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("Headers:", dict(request.headers))
    print("Payload:", data)
    print("="*60)

    return jsonify({"status": "received"}), 200

@app.route("/", methods=["GET"])
def home():
    return "✅ Flask webhook server is running", 200

if __name__ == "__main__":
    app.run(port=5000, debug=True)
