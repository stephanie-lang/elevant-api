from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.get("/")
def home():
    return "Elevant API is running!"

@app.post("/score")
def score():
    body = request.get_json(force=True) or {}
    state = body.get("state", "")
    city = body.get("city", "")
    place = body.get("place", "")
    return jsonify({
        "decision": "CAUTION",
        "score_0_100": 63,
        "why_summary": f"Preliminary evaluation for {city or place or state} (demo response)."
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8080"))
    app.run(host="0.0.0.0", port=port)
