from flask import Flask
import os
from datetime import datetime

app = Flask(__name__)


@app.route("/")
def home():
    return f"""
    <!DOCTYPE html>
    <html lang="th">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>XAUUSD Signal</title>

        <style>
            body {{
                margin: 0;
                background: #111827;
                color: white;
                font-family: Arial, sans-serif;
                display: flex;
                justify-content: center;
                align-items: center;
                min-height: 100vh;
            }}

            .card {{
                width: 90%;
                max-width: 600px;
                background: #1f2937;
                border-radius: 20px;
                padding: 30px;
                box-sizing: border-box;
                text-align: center;
            }}

            h1 {{
                margin-top: 0;
            }}

            .status {{
                color: #22c55e;
                font-size: 24px;
                font-weight: bold;
            }}

            .info {{
                margin-top: 20px;
                color: #9ca3af;
            }}
        </style>
    </head>

    <body>
        <div class="card">
            <h1>🟡 XAUUSD SIGNAL</h1>

            <div class="status">
                SYSTEM ONLINE
            </div>

            <div class="info">
                Gold Signal Engine
            </div>

            <div class="info">
                Server Time: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
            </div>
        </div>
    </body>
    </html>
    """


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
