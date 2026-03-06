from db_config import get_connection

try:
    conn = get_connection()
    print("✅ Connected to MySQL successfully!")
    cur = conn.cursor()
    cur.execute("SHOW TABLES;")
    print("Tables:", cur.fetchall())
    conn.close()
except Exception as e:
    print("❌ DB connection failed:", e)