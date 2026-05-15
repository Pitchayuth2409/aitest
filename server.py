#server.py

from flask import Flask, request, jsonify
import os

app = Flask(__name__)

print(">>> server.py LOADED from:", os.path.abspath(__file__))

@app.get("/")
def root():
    return "ROOT OK", 200

@app.post("/scan")
def scan():
    """
    Simple test endpoint to prove /scan works.
    It just echoes back the target and ports.
    """
    data = request.get_json(force=True, silent=True) or {}
    target = data.get("target")
    ports = data.get("ports")

    return jsonify({
        "status": "ok",
        "message": "scan endpoint is working",
        "target": target,
        "ports": ports,
    })

if __name__ == "__main__":
    print(">>> Starting Flask app with routes:")
    print(app.url_map)  # show all routes on startup
    app.run(host="0.0.0.0", port=9877, debug=True)
