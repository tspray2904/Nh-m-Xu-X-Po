"""
WSGI Entry Point cho Cloud Server (Render, Railway, Koyeb, Fly.io)
Chạy qua: gunicorn wsgi:app
"""
import os
import sys

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
WEB_DEMO_DIR = os.path.join(ROOT_DIR, "web_demo")

if WEB_DEMO_DIR not in sys.path:
    sys.path.insert(0, WEB_DEMO_DIR)

from app import app

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
