from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():
    keyword = request.args.get("q")  # lấy từ khóa từ URL

    conn = sqlite3.connect("news.db")
    cursor = conn.cursor()

    if keyword:
        cursor.execute("""
        SELECT title, link, created_at 
        FROM articles 
        WHERE title LIKE ?
        ORDER BY created_at DESC
        LIMIT 20
        """, ('%' + keyword + '%',))
    else:
        cursor.execute("""
        SELECT title, link, created_at 
        FROM articles 
        ORDER BY created_at DESC
        LIMIT 20
        """)

    articles = cursor.fetchall()
    conn.close()

    return render_template("index.html", articles=articles, keyword=keyword)

if __name__ == "__main__":
    app.run(debug=True)