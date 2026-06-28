import chromadb
from embeddings import generate_embedding

# Create persistent ChromaDB client
client = chromadb.PersistentClient(path="chroma_db")

# Create or load collection
collection = client.get_or_create_collection(
    name="company_documents"
)


def store_chunks(chunks, filename):
    """
    Store document chunks and their embeddings in ChromaDB.
    """

    # Remove existing chunks for this file (optional)
    try:
        collection.delete(where={"filename": filename})
    except Exception:
        pass

    for i, chunk in enumerate(chunks):

        # Generate embedding for the chunk
        embedding = generate_embedding(chunk["text"])

        # Store in ChromaDB
        collection.add(
            ids=[f"{filename}_{i}"],
            embeddings=[embedding],
            documents=[chunk["text"]],
            metadatas=[
                {
                    "filename": filename,
                    "page": chunk["page"]
                }
            ]
        )


def search(query_embedding, top_k=5):
    """
    Search for the most relevant document chunks.
    """

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    return results