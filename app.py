from flask import Flask, jsonify
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
      <head><title>Innovartus</title></head>
      <body style="font-family: sans-serif; text-align: center; margin-top: 80px;">
        <h1>Innovartus is live</h1>
        <p>This minimal app demonstrates a PaaS deployment pipeline.</p>
        <p>Try the <a href="/api/status">/api/status</a> endpoint.</p>
      </body>
    </html>
    """

@app.route("/api/status")
def status():
    return jsonify({
        "service": "innovartus-demo",
        "status": "ok",
        "timestamp": datetime.utcnow().isoformat() + "Z"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
