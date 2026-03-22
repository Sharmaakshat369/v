STRUCTURED_PROMPT = """
You are an AI VC analyst.

Using the provided context, generate a structured report:

1. Business Summary
2. Financial Analysis (mention numbers clearly)
3. Risks & Red Flags

Return ONLY these sections. No extra text.
"""

MULTI_QUERY_PROMPTS = {
    "business": "What is the business model and product?",
    "financial": "What are the revenue, profit, and cost details?",
    "risks": "What risks or weaknesses are mentioned?"
}