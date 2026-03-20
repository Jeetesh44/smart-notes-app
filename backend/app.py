from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime
import os

app = Flask(__name__)
CORS(app)

# In-memory storage
notes = []
note_id = 1


# =========================
# CREATE NOTE
# =========================
@app.route('/notes', methods=['POST'])
def create_note():
    global note_id
    data = request.json

    if not data or not data.get("text"):
        return jsonify({"error": "Note text is required"}), 400

    note = {
        "id": note_id,
        "text": data["text"],
        "created_at": datetime.now().strftime("%d-%m-%Y %I:%M %p")
    }

    notes.append(note)
    note_id += 1

    return jsonify(note), 201


# =========================
# GET ALL NOTES
# =========================
@app.route('/notes', methods=['GET'])
def get_notes():
    return jsonify(notes), 200


# =========================
# UPDATE NOTE
# =========================
@app.route('/notes/<int:id>', methods=['PUT'])
def update_note(id):
    data = request.json

    for note in notes:
        if note['id'] == id:
            note['text'] = data.get("text", note['text'])
            return jsonify(note), 200

    return jsonify({"error": "Note not found"}), 404


# =========================
# DELETE NOTE
# =========================
@app.route('/notes/<int:id>', methods=['DELETE'])
def delete_note(id):
    global notes

    before = len(notes)
    notes = [n for n in notes if n['id'] != id]

    if len(notes) == before:
        return jsonify({"error": "Note not found"}), 404

    return jsonify({"message": "Deleted successfully"}), 200


# =========================
# SEARCH NOTES
# =========================
@app.route('/search', methods=['GET'])
def search_notes():
    query = request.args.get('q', '').strip().lower()

    if not query:
        return jsonify({
            "results": notes,
            "count": len(notes)
        }), 200

    results = [n for n in notes if query in n['text'].lower()]

    return jsonify({
        "results": results,
        "count": len(results)
    }), 200


# =========================
# ANALYTICS (STATS)
# =========================
@app.route('/stats', methods=['GET'])
def stats():
    total = len(notes)

    return jsonify({
        "total_notes": total
    }), 200
@app.route('/')
def home():
    return "Smart Notes API is running!"

# =========================
# RUN SERVER
# =========================

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)