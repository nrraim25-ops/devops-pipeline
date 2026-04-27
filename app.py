from flask import Flask
import datetime
import random

app = Flask(__name__)

quotes = [
    "Code is poetry",
    "DevOps is a mindset",
    "Containers are awesome",
    "Automate everything",
    "Keep learning everyday"
]

@app.route('/')
def home():
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    quote = random.choice(quotes)
    return f"""
    <html>
    <body style="background:#0a0a2a;color:white;font-family:monospace;text-align:center;padding:50px;">
        <h1 style="color:#00ffaa;">✨ DevOps Pipeline Demo ✨</h1>
        <p><strong>Time:</strong> {now}</p>
        <p><strong>Quote:</strong> {quote}</p>
        <p><strong>Pipeline:</strong> GitHub → Jenkins → Docker → Kubernetes → Nagios</p>
        <hr>
        <p style="font-size:12px;">✓ All stages complete</p>
    </body>
    </html>
    """
