import os
import mysql.connector
from PyPDF2 import PdfReader

DB = {
    "host": "localhost",
    "user": "root",
    "password": "31B7DE07EFa",
    "database": "sporttech"
}

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

def extract_pdf_text(path):
    text = ""
    try:
        reader = PdfReader(path)
        for page in reader.pages:
            if page.extract_text():
                text += page.extract_text() + " "
    except:
        pass
    return text.lower()

def extract_txt_text(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read().lower()
    except:
        return ""

conn = mysql.connector.connect(**DB)
cur = conn.cursor()

cur.execute("DELETE FROM documents")

pdf_dir = os.path.join(DATA_DIR, "pdfs")
for f in os.listdir(pdf_dir):
    content = extract_pdf_text(os.path.join(pdf_dir, f))
    cur.execute(
        "INSERT INTO documents (title, type, filename, description, content) VALUES (%s,%s,%s,%s,%s)",
        (f.replace(".pdf",""), "PDF", f, "Document PDF sport & technologie", content)
    )

img_dir = os.path.join(DATA_DIR, "images")
for f in os.listdir(img_dir):
    cur.execute(
        "INSERT INTO documents (title, type, filename, description, content) VALUES (%s,%s,%s,%s,%s)",
        (f.replace(".png",""), "IMAGE", f, "Image sport & technologie", f.lower())
    )

vid_dir = os.path.join(DATA_DIR, "videos")
txt_dir = os.path.join(DATA_DIR, "transcripts")

for f in os.listdir(vid_dir):
    base = f.replace(".mp4","")
    txt_path = os.path.join(txt_dir, base + ".txt")
    content = extract_txt_text(txt_path)
    cur.execute(
        "INSERT INTO documents (title, type, filename, description, content) VALUES (%s,%s,%s,%s,%s)",
        (base, "VIDEO", f, "Vidéo sport & technologie", content)
    )

conn.commit()
conn.close()
print("Indexation terminée")
