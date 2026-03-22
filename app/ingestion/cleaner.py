def clean_text(documents):
    cleaned_docs = []

    for doc in documents:
        text = doc.page_content

        # Basic cleaning
        text = text.replace("\n", " ")
        text = text.strip()

        doc.page_content = text
        cleaned_docs.append(doc)

    return cleaned_docs