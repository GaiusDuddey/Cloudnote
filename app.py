import os
from flask import Flask, render_template, request, redirect, url_for
from google.cloud import firestore

app = Flask(__name__)

# Automatically uses GCP credentials when deployed on Cloud Run
# or Application Default Credentials (ADC) when running locally
db = firestore.Client()
notes_ref = db.collection("notes")


@app.route("/", methods=["GET"])
def index():
    # Fetch all notes ordered by creation time (newest first)
    docs = notes_ref.order_by("timestamp", direction=firestore.Query.DESCENDING).stream()
    notes = [{"id": doc.id, **doc.to_dict()} for doc in docs]
    return render_template("index.html", notes=notes)


@app.route("/add", methods=["POST"])
def add_note():
    content = request.form.get("content", "").strip()
    if content:
        notes_ref.add({
            "content": content,
            "timestamp": firestore.SERVER_TIMESTAMP,
        })
    return redirect(url_for("index"))


@app.route("/update/<note_id>", methods=["POST"])
def update_note(note_id):
    content = request.form.get("content", "").strip()
    if content:
        notes_ref.document(note_id).update({"content": content})
    return redirect(url_for("index"))


@app.route("/delete/<note_id>", methods=["POST"])
def delete_note(note_id):
    notes_ref.document(note_id).delete()
    return redirect(url_for("index"))


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port, debug=True)
