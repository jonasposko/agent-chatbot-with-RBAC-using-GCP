import os
import uvicorn
from google.adk.cli.fast_api import get_fast_api_app

# The folder containing your agent package — this file sits in the project
# root, right next to your agent package folder.
AGENT_DIR = os.path.dirname(os.path.abspath(__file__))

# Turn your agent into a FastAPI web app (the API your frontend will call).
app = get_fast_api_app(
    agents_dir=AGENT_DIR,
    allow_origins=["*"],  # POC only. Later: list ONLY your frontend's domain.
    web=True,             # also serve the chat UI — handy for your demo
)

if __name__ == "__main__":
    # Cloud Run tells the container which port to use via the PORT env var.
    port = int(os.environ.get("PORT", 8080))
    uvicorn.run(app, host="0.0.0.0", port=port)

