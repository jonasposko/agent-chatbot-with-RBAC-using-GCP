# Role-Aware RAG Chatbot on Google Cloud (ADK + Vertex AI)

A simple but production-minded **Retrieval-Augmented Generation (RAG)** chatbot built with Google's
**Agent Development Kit (ADK)** and **Vertex AI RAG Engine**, deployed as an API on **Cloud Run**.

It answers questions grounded in **your own PDF documents** — with **role-based access**, **source
citations**, and **multilingual** replies. Built as a learning project, so it's a good starting point
if you want your own document chatbot.

---

## Features
- 🔎 **Grounded answers** from your PDFs (Vertex AI RAG Engine) — no hallucinating
- 🔗 **Source citations** — links back to the original document
- 🔐 **Role-based access (RBAC)** — each role (student / staff / leadership) only sees its own documents
- 🌍 **Multilingual** — replies in the language the user asks in
- 🛡️ **Guardrails** — stays on-topic, declines out-of-scope requests
- 🚀 **Deployed as an API** on Cloud Run (FastAPI, served by ADK)

## Architecture (one line)
`User → Cloud Run (ADK agent) → Vertex AI RAG (role-scoped retrieval) + Gemini → grounded answer with citations`

Documents live in **Cloud Storage**; each role has its **own corpus**, and the agent only queries the
corpora that role is allowed to see.

## What's in this repo
| File | Purpose |
|------|---------|
| `agent.py` | The agent — RBAC, the retrieval tool, citations, instructions |
| `main.py` | FastAPI entry point (serves the agent as an API for Cloud Run) |
| `setup_corpus.py` | One-time: create a **single** corpus + import your docs |
| `setup_rbac_corpora.py` | One-time: create the **3 per-role** corpora + import docs |
| `test_rbac.py` | Verify role-based access works (which docs each role can reach) |
| `requirements.txt` | Python dependencies |
| `Dockerfile` | Container image for Cloud Run *(rename `Dockerfile.txt` → `Dockerfile`)* |

## Prerequisites
- A **Google Cloud project** with billing enabled
- `gcloud` CLI and **Python 3.12**
- Some **PDF files** in a Cloud Storage bucket

## Make it yours (what to change)
Open each file's `# ==== CONFIGURE ME ====` block and set:
1. **Project & region** — `GOOGLE_CLOUD_PROJECT`, `GOOGLE_CLOUD_LOCATION` (env vars or the constants).
2. **Bucket names** — in the setup scripts, point them at your buckets.
3. **Corpus IDs** — the setup script prints a `CORPUS_NAME` per role; paste them into `agent.py`.
4. **Org name / model** — `ORG_NAME` and `MODEL` in `agent.py`.

## Project structure (how ADK finds your agent)
ADK discovers agents as **packages**, so put `agent.py` inside a folder with an `__init__.py`:
```
your-repo/
├─ rag_agent/
│  ├─ __init__.py     # one line:  from . import agent
│  ├─ agent.py
│  └─ .env            # local-run config (below)
├─ main.py
├─ requirements.txt
└─ Dockerfile
```
`rag_agent/.env` (for local runs — tells ADK to use Vertex AI):
```
GOOGLE_GENAI_USE_VERTEXAI=TRUE
GOOGLE_CLOUD_PROJECT=your-gcp-project-id
GOOGLE_CLOUD_LOCATION=us-central1
```

## Quick start
```bash
# 0. one-time: enable the required APIs
gcloud services enable aiplatform.googleapis.com vectorsearch.googleapis.com \
  run.googleapis.com cloudbuild.googleapis.com artifactregistry.googleapis.com

# 1. install dependencies (in a virtualenv)
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 2. put your PDFs in Cloud Storage buckets, then create the corpora
python setup_rbac_corpora.py
#    → paste the printed CORPUS_NAME values + your project into agent.py's CONFIGURE ME block

# 3. run locally
adk run rag_agent        # terminal chat
# or:  adk web           # browser UI (open the printed URL)

# 4. deploy to Cloud Run
gcloud run deploy rag-agent --source . --region us-central1 \
  --allow-unauthenticated --memory 2Gi \
  --set-env-vars="GOOGLE_GENAI_USE_VERTEXAI=TRUE,GOOGLE_CLOUD_PROJECT=your-gcp-project-id,GOOGLE_CLOUD_LOCATION=us-central1"
```

## Calling it from a frontend
It's a standard ADK FastAPI app. Create a session (passing the user's role), then send messages:
```
POST /apps/<agent>/users/{userId}/sessions/{sessionId}   body: {"role": "staff"}
POST /run   body: {"app_name": "<agent>", "user_id": "...", "session_id": "...",
                   "new_message": {"role": "user", "parts": [{"text": "your question"}]}}
```
The reply is a JSON array of events; the answer text is in `content.parts[].text`.

## ⚠️ This is a proof of concept
Deliberately simplified. For production you'd add: **verified identity** (the role here is trusted from
the client, not a real login), **persistent sessions** (this uses in-memory), a **document-management-system
sync** instead of manual imports, and **audit logging**.

## License
MIT — do whatever you like; no warranty.
