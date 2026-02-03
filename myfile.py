from flask import Flask, request
import random

app = Flask(__name__)

# Shared HTML template
def base_template(content):
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Cool Flask App</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                background: linear-gradient(135deg, #667eea, #764ba2);
                color: white;
                text-align: center;
                padding-top: 50px;
            }}
            .card {{
                background: rgba(255, 255, 255, 0.15);
                padding: 30px;
                border-radius: 15px;
                width: 400px;
                margin: auto;
                box-shadow: 0 10px 25px rgba(0,0,0,0.3);
            }}
            h1 {{
                margin-bottom: 10px;
            }}
            p {{
                font-size: 18px;
            }}
            a {{
                display: inline-block;
                margin: 10px;
                padding: 10px 15px;
                background: white;
                color: #764ba2;
                text-decoration: none;
                border-radius: 8px;
                font-weight: bold;
            }}
            a:hover {{
                background: #f1f1f1;
            }}
        </style>
    </head>
    <body>
        <div class="card">
            {content}
        </div>
    </body>
    </html>
    """

# Home – Uppercase name
@app.route("/")
def home():
    name = request.args.get("name", "Guest")
    content = f"""
        <h1>HELLO {name.upper()} 👋</h1>
        <p>Welcome to your cool Flask app</p>
        <a href="/reverse?name={name}">Reverse</a>
        <a href="/stats?name={name}">Stats</a>
        <a href="/emoji?name={name}">Emoji Mode</a>
        <a href="/compliment?name={name}">Compliment</a>
    """
    return base_template(content)

# Reverse name
@app.route("/reverse")
def reverse():
    name = request.args.get("name", "Guest")
    content = f"""
        <h1>{name[::-1].upper()}</h1>
        <p>Your name, but reversed 🔁</p>
        <a href="/?name={name}">Back</a>
    """
    return base_template(content)

# Name statistics
@app.route("/stats")
def stats():
    name = request.args.get("name", "")
    vowels = sum(1 for c in name.lower() if c in "aeiou")
    content = f"""
        <h1>{name.upper()}</h1>
        <p>Length: {len(name)}</p>
        <p>Vowels: {vowels}</p>
        <a href="/?name={name}">Back</a>
    """
    return base_template(content)

# Emoji mode
@app.route("/emoji")
def emoji():
    name = request.args.get("name", "Guest")
    emojis = ["🔥", "😎", "🚀", "✨", "👑"]
    content = f"""
        <h1>{random.choice(emojis)} {name.upper()} {random.choice(emojis)}</h1>
        <p>Emoji mode activated</p>
        <a href="/?name={name}">Back</a>
    """
    return base_template(content)

# Random compliment
@app.route("/compliment")
def compliment():
    name = request.args.get("name", "Guest")
    compliments = [
        "You’re awesome!",
        "You have great taste!",
        "You’re built different 💪",
        "Flask suits you 😄",
        "Future legend loading… 🚀"
    ]
    content = f"""
        <h1>{name.upper()}</h1>
        <p>{random.choice(compliments)}</p>
        <a href="/?name={name}">Back</a>
    """
    return base_template(content)

if __name__ == "__main__":
    app.run(debug=True)
