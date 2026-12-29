#!/usr/bin/env python3
"""
Honey HTTP - A web honeypot that serves honey recipes instead of web pages.
Every request gets a recipe. Every 404 gets a recipe. There is no escape from recipes.
"""

import http.server
import json
import random
import time
from urllib.parse import urlparse

RECIPES = {
    "hot_honey": {
        "name": "Hot Honey Drizzle",
        "difficulty": "Easy (unlike your firewall config)",
        "prep_time": "5 minutes",
        "bear_approved": True,
        "ingredients": [
            "1 cup raw honey (from your honeypot reserves)",
            "2 tbsp cayenne pepper",
            "1 tbsp red pepper flakes",
            "1 tsp apple cider vinegar",
            "A pinch of regret for port scanning this server",
        ],
        "instructions": [
            "Warm the honey in a saucepan over low heat.",
            "Add cayenne and red pepper flakes. Stir gently.",
            "Simmer for 5 minutes (longer than your nmap scan took).",
            "Remove from heat and stir in vinegar.",
            "Drizzle on pizza, chicken, or your failed exploit attempts.",
        ],
    },
    "honey_garlic": {
        "name": "Honey Garlic Sauce",
        "difficulty": "Medium (like your OSCP exam)",
        "prep_time": "15 minutes",
        "bear_approved": True,
        "ingredients": [
            "1/2 cup honey",
            "1/4 cup soy sauce",
            "8 cloves garlic, minced",
            "1 tbsp sesame oil",
            "1 tbsp cornstarch",
            "Your hopes of finding an open admin panel",
        ],
        "instructions": [
            "Mince the garlic (like you're trying to mince through our WAF).",
            "Combine honey, soy sauce, and sesame oil.",
            "Cook garlic until fragrant (~2 minutes, faster than your SQLi attempts).",
            "Add honey mixture and simmer until thickened.",
            "Serve over chicken. Not over exploit code.",
        ],
    },
    "honey_lemon_tea": {
        "name": "Honey Lemon Recovery Tea",
        "difficulty": "Easy (you need this after getting caught)",
        "prep_time": "3 minutes",
        "bear_approved": False,
        "ingredients": [
            "2 tbsp honey",
            "Juice of 1 lemon",
            "1 cup hot water",
            "1 cinnamon stick (optional)",
            "The realization that you connected to a honeypot",
        ],
        "instructions": [
            "Boil water (the only thing you've successfully executed today).",
            "Squeeze lemon juice into a mug.",
            "Add honey and stir.",
            "Sip slowly while contemplating your life choices.",
            "Consider a career in beekeeping instead.",
        ],
    },
    "baklava": {
        "name": "Honeyed Baklava",
        "difficulty": "Hard (like explaining to your boss why you're on a honeypot)",
        "prep_time": "90 minutes",
        "bear_approved": True,
        "ingredients": [
            "1 package phyllo dough",
            "2 cups mixed nuts, chopped",
            "1 cup honey",
            "1/2 cup butter, melted",
            "1 tsp cinnamon",
            "0 shells (you won't be getting one here)",
        ],
        "instructions": [
            "Layer phyllo sheets with butter (each layer is a firewall rule you missed).",
            "Spread nut mixture between layers.",
            "Cut into diamond shapes (like our IDS cutting through your traffic).",
            "Bake at 350°F for 50 minutes.",
            "Pour honey syrup over hot baklava.",
            "Realize this recipe was more productive than your scan.",
        ],
    },
}


PAGE_TEMPLATE = """<!DOCTYPE html>
<html>
<head>
    <title>Definitely a Normal Web Server</title>
    <style>
        body {{
            font-family: 'Comic Sans MS', cursive;
            background: linear-gradient(135deg, #f5af19, #f12711);
            color: #333;
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
        }}
        .honey-banner {{
            text-align: center;
            font-size: 48px;
            margin: 20px 0;
        }}
        .recipe-card {{
            background: rgba(255, 255, 255, 0.9);
            border-radius: 15px;
            padding: 20px;
            margin: 20px 0;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }}
        h1 {{ color: #b8860b; }}
        h2 {{ color: #daa520; }}
        .warning {{ color: red; font-weight: bold; }}
        .bee {{ display: inline-block; animation: buzz 0.1s infinite alternate; }}
        @keyframes buzz {{ from {{ transform: translateY(-1px); }} to {{ transform: translateY(1px); }} }}
    </style>
</head>
<body>
    <div class="honey-banner">🍯🐝🍯🐝🍯</div>
    <h1>Welcome to Definitely a Normal Web Server</h1>
    <p class="warning">NOTICE: This server has been secured with 100% real honey.</p>
    <p>You requested: <code>{path}</code></p>
    <p>We don't have that. But we DO have this recipe:</p>
    <div class="recipe-card">
        <h2>{recipe_name}</h2>
        <p><strong>Difficulty:</strong> {difficulty}</p>
        <p><strong>Prep Time:</strong> {prep_time}</p>
        <p><strong>Bear Approved:</strong> {bear_approved}</p>
        <h3>Ingredients:</h3>
        <ul>{ingredients}</ul>
        <h3>Instructions:</h3>
        <ol>{instructions}</ol>
    </div>
    <hr>
    <p style="text-align: center;">
        <span class="bee">🐝</span>
        Powered by Real Honey Pots |
        Your IP has been logged |
        A bear is on its way
        <span class="bee">🐝</span>
    </p>
</body>
</html>"""


class HoneyHTTPHandler(http.server.BaseHTTPRequestHandler):
    """HTTP handler that serves honey recipes for every request."""

    def log_message(self, format, *args):
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{timestamp}] [HONEY-HTTP] {self.client_address[0]} - {format % args}")

    def serve_honey(self, path):
        """Every path gets honey. There is no escape."""
        recipe_key = random.choice(list(RECIPES.keys()))
        recipe = RECIPES[recipe_key]

        ingredients_html = "".join(f"<li>{i}</li>" for i in recipe["ingredients"])
        instructions_html = "".join(f"<li>{i}</li>" for i in recipe["instructions"])

        html = PAGE_TEMPLATE.format(
            path=path,
            recipe_name=recipe["name"],
            difficulty=recipe["difficulty"],
            prep_time=recipe["prep_time"],
            bear_approved="🐻 YES" if recipe["bear_approved"] else "🐻 No (bears have standards)",
            ingredients=ingredients_html,
            instructions=instructions_html,
        )

        self.send_response(200)  # Everything is 200 OK when you have honey
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("X-Powered-By", "Real Honey")
        self.send_header("X-Honey-Type", "Manuka")
        self.send_header("X-Bear-Status", "Approaching")
        self.send_header("X-Bee-Count", str(random.randint(1000, 50000)))
        self.send_header("Set-Cookie", "session=honey; Path=/; HttpOnly; Delicious")
        self.end_headers()
        self.wfile.write(html.encode())

    def do_GET(self):
        print(f"[*] GET {self.path} - Serving honey instead of content")
        self.serve_honey(self.path)

    def do_POST(self):
        print(f"[*] POST {self.path} - Nice try. Here's a recipe.")
        self.serve_honey(self.path)

    def do_PUT(self):
        print(f"[*] PUT {self.path} - You can't PUT honey back. It's yours now.")
        self.serve_honey(self.path)

    def do_DELETE(self):
        print(f"[*] DELETE {self.path} - You cannot delete honey. Honey is forever.")
        self.serve_honey(self.path)

    def do_OPTIONS(self):
        print(f"[*] OPTIONS {self.path} - Your only option is honey.")
        self.send_response(200)
        self.send_header("Allow", "GET, POST, PUT, DELETE, HONEY")
        self.send_header("X-Options", "You have none. Only honey.")
        self.end_headers()

    def version_string(self):
        return "Apache/2.4.52 (Definitely Not Honey)"


def start_server(host="0.0.0.0", port=8080):
    """Start the Honey HTTP server."""
    print(f"[*] Starting Honey HTTP on {host}:{port}")
    print(f"[*] Every request gets a recipe. No exceptions.")
    print(f"[*] The bees are watching.\n")

    server = http.server.HTTPServer((host, port), HoneyHTTPHandler)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n[*] Honey HTTP shutting down. Jars sealed.")
        server.shutdown()


if __name__ == "__main__":
    start_server()
