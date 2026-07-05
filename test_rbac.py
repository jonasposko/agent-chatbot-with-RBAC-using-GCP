from vertexai import rag
from agent import ACCESS  # importing also runs vertexai.init()

def sources(role, query):
    out = set()
    for corpus in ACCESS[role]:  # one corpus per query
        resp = rag.retrieval_query(
            text=query,
            rag_resources=[rag.RagResource(rag_corpus=corpus)],
        )
        for c in resp.contexts.contexts:
            out.add(getattr(c, "source_display_name", "") or getattr(c, "source_uri", "?"))
    return sorted(out)


for q in ["financial report figures", "HR leave policy for staff", "student code of conduct"]:
    print(f"\nQ: {q!r}")
    for role in ["student", "staff", "leadership"]:
        print(f"  {role:11}: {sources(role, q)}")

