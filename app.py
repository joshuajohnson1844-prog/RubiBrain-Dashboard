from flask import Flask, request
import os

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        if request.form.get("password") == os.getenv("DASHBOARD_PASS", "rubibrain2025"):
            return "<h2>🎉 Welcome to RubiBrain Dashboard</h2><p>✅ Your deployment is LIVE!</p>"
        return "<p>❌ Wrong password, try again.</p>"
    return '''
        <form method="post" style="padding: 50px; font-family: Arial;">
            <h2>🧠 RubiBrain Analytics</h2>
            <input type="password" name="password" placeholder="Enter password" style="padding: 10px; margin: 10px;">
            <input type="submit" value="Login" style="padding: 10px; background: #667eea; color: white; border: none;">
        </form>
    '''

@app.route("/health")
def health():
    return {"status": "healthy", "service": "RubiBrain Analytics"}

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)