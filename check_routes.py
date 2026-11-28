import sys
sys.path.insert(0, r'C:\Users\thinht.PC00\.gemini\antigravity\scratch\pickleball_presentation\web_demo')
import app

print("--- Flask Registered Endpoints ---")
for rule in app.app.url_map.iter_rules():
    methods = [m for m in rule.methods if m not in ('HEAD', 'OPTIONS')]
    print(f"{rule.rule:35} | {', '.join(methods):12} | endpoint: {rule.endpoint}")
