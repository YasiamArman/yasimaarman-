from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Site Live 🔥"

# 👇 Ye line important hai (Render ke liye)
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
