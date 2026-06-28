from typing import List, Dict


def chunk_text(pages: List[Dict], chunk_size=500, overlap=100):
    """
    Splits extracted PDF pages into overlapping chunks.

    Args:
        pages: [
            {"page":1, "text":"..."},
            {"page":2, "text":"..."}
        ]

    Returns:
        List of chunks with metadata.
    """

    chunks = []

    for page in pages:

        words = page["text"].split()

        start = 0

        while start < len(words):

            end = start + chunk_size

            chunk = " ".join(words[start:end])

            chunks.append({
                "page": page["page"],
                "text": chunk
            })

            start += chunk_size - overlap

    return chunks