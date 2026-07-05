"""One-time setup: create a SINGLE corpus and import your documents into it.
(Use setup_rbac_corpora.py instead if you want per-role access control.)"""

import vertexai
from vertexai import rag

# ==================== CONFIGURE ME ====================
PROJECT_ID = "your-gcp-project-id"
LOCATION   = "us-central1"

# Cloud Storage bucket(s)/folder(s) holding your PDFs.
BUCKETS = [
    "gs://your-bucket-1",
    "gs://your-bucket-2",
]
# =====================================================

vertexai.init(project=PROJECT_ID, location=LOCATION)

print("Creating corpus...")
corpus = rag.create_corpus(display_name="knowledge-base")
print("Corpus created:", corpus.name)

print("Importing files (this can take a few minutes)...")
rag.import_files(corpus.name, paths=BUCKETS)

print("\nFiles now in the corpus:")
for f in rag.list_files(corpus.name):
    print("  -", f.display_name)

print("\n=== COPY THIS CORPUS NAME (for agent.py) ===")
print(corpus.name)
