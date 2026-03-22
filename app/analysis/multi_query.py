from .prompts import MULTI_QUERY_PROMPTS

def run_multi_query(retriever):
    results = {}

    for key, query in MULTI_QUERY_PROMPTS.items():
        docs = retriever.get_relevant_documents(query)
        combined_text = "\n".join([doc.page_content for doc in docs])
        results[key] = combined_text

    return results