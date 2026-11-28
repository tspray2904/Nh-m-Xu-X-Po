import sqlite3

db_path = r'C:\Users\thinht.PC00\.gemini\antigravity\scratch\pickleball_presentation\web_demo\pickleball_demo.db'
conn = sqlite3.connect(db_path)
cursor = conn.cursor()
cursor.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name;")
tables = [r[0] for r in cursor.fetchall() if not r[0].startswith('sqlite_')]
print(f"Total tables: {len(tables)}")
for t in tables:
    cursor.execute(f"SELECT count(*) FROM {t}")
    cnt = cursor.fetchone()[0]
    cursor.execute(f"PRAGMA table_info({t})")
    cols = [c[1] for c in cursor.fetchall()]
    print(f"- {t:25} ({cnt:2} rows) | cols: {', '.join(cols[:5])}...")
conn.close()
