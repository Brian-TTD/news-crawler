import sqlite3
from datetime import datetime

conn = sqlite3.connect("news.db")
cursor = conn.cursor()

# 1. Lấy toàn bộ dữ liệu
print("=== ALL DATA ===")
cursor.execute("SELECT title, link, created_at FROM articles")
rows = cursor.fetchall()
for row in rows:
    print(row)

# 2. Tìm tin chứa 'AI'
print("\n=== AI NEWS ===")
cursor.execute("""
SELECT title, link, created_at 
FROM articles 
WHERE title LIKE '%AI%'
""")
for row in cursor.fetchall():
    print(row)

# 3. Tin hôm nay
print("\n=== TODAY NEWS ===")
today = datetime.now().strftime("%Y-%m-%d")

cursor.execute(f"""
SELECT title, link, created_at 
FROM articles 
WHERE created_at LIKE '{today}%'
""")
for row in cursor.fetchall():
    print(row)

# 4. 5 tin mới nhất
print("\n=== LATEST 5 ===")
cursor.execute("""
SELECT title, link, created_at 
FROM articles 
ORDER BY created_at DESC
LIMIT 5
""")
for row in cursor.fetchall():
    print(row)

# 👉 Đóng kết nối cuối cùng
conn.close()