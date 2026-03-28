import requests
from bs4 import BeautifulSoup
import sqlite3
from datetime import datetime

# Kết nối database
conn = sqlite3.connect("news.db")
cursor = conn.cursor()

# Tạo bảng (thêm cột created_at)
cursor.execute("""
CREATE TABLE IF NOT EXISTS articles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    link TEXT UNIQUE,
    created_at TEXT
)
""")

url = "https://vnexpress.net/"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

articles = soup.find_all("h3", class_="title-news")

keywords = ["kinh tế", "AI", "công nghệ"]

for article in articles:
    title = article.get_text(strip=True)
    link = article.a["href"]

    if any(keyword.lower() in title.lower() for keyword in keywords):
        try:
            cursor.execute(
                "INSERT INTO articles (title, link, created_at) VALUES (?, ?, ?)",
                (title, link, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
            )
        except:
            pass

conn.commit()
conn.close()

print("Đã lưu dữ liệu + timestamp")