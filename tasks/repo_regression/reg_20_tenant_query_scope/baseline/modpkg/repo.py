def get_doc(docs: dict[str, dict], tenant: str, doc_id: str) -> dict | None:
    return docs.get(doc_id)  # BUG: ignores tenant ownership!
