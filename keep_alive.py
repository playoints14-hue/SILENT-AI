"""
Standalone keep-alive pinger.
Run it on any always-on place (your PC, another free host) to ping the bot every 5 minutes.
    python keep_alive.py
Optional: set URL env var to override.
"""
import os
import time
import urllib.request

URL = os.getenv("URL", "https://silent-ai-o1ef.onrender.com") .rstrip("/") + "/health"

while True:
    try:
        with urllib.request.urlopen(URL, timeout=30) as r:
            print(time.strftime("%H:%M:%S"), "ping ->", r.status, flush=True)
    except Exception as e:
        print(time.strftime("%H:%M:%S"), "ping failed:", e, flush=True)
    time.sleep(300)
