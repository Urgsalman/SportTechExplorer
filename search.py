import mysql.connector
import re

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "31B7DE07EFa",
    "database": "sporttech"
}

def tokenize(text):
    if not text: return []
    return re.findall(r"\b\w+\b", text.lower())

def compute_score(query_words, title, content):
    score = 0
    title = title.lower()
    content = content.lower() if content else ""

    for w in query_words:
        if w in title:
            score += 10 
        score += content.count(w) * 3

    return score

def search_documents(query):
    results = []
    query_words = tokenize(query)
    
    if not query_words:
        return []

    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT title, type, filename, description, content FROM documents")
        rows = cursor.fetchall()

        for row in rows:
            score = compute_score(query_words, row['title'], row['content'])

            if score > 0:
                results.append({
                    "title": row['title'],
                    "type": row['type'],
                    "filename": row['filename'],
                    "description": row['description'],
                    "score": score
                })

        conn.close()
    except Exception as e:
        print(f"Erreur de connexion : {e}")

    results.sort(key=lambda x: x["score"], reverse=True)
    return results