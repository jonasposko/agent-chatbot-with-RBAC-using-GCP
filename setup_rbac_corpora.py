"""One-time setup: create one RAG corpus per role and import its documents.
Run this once, then paste the printed CORPUS_NAME values into agent.py."""

import vertexai
from vertexai import rag

# ==================== CONFIGURE ME ====================
PROJECT_ID = "your-gcp-project-id"
LOCATION   = "us-central1"

# One Cloud Storage bucket (or folder) per role — put your PDFs in these first.
roles = {
    "student":    "gs://your-student-bucket",
    "staff":      "gs://your-staff-bucket",
    "leadership": "gs://your-leadership-bucket",
}
# =====================================================

vertexai.init(project=PROJECT_ID, location=LOCATION)

for role, bucket in roles.items():
    print(f"\n=== {role} ===")
    corpus = rag.create_corpus(display_name=f"{role}-corpus")
    rag.import_files(corpus.name, paths=[bucket])
    files = list(rag.list_files(corpus.name))
    print(f"Imported {len(files)} file(s) from {bucket}")
    print("CORPUS_NAME:", corpus.name)   # <-- paste this into agent.py
