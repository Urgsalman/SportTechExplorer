from flask import Flask, render_template, request, send_from_directory
from search import search_documents
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/search")
def search():
    query = request.args.get("q", "")
    results = search_documents(query)
    return render_template("resultats.html", query=query, results=results)

@app.route("/data/<path:filepath>")
def serve_data(filepath):
    return send_from_directory(DATA_DIR, filepath)

if __name__ == "__main__":
    app.run(debug=True)
