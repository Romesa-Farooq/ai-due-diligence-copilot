from embeddings import generate_embedding
from vector_store import search


def retrieve(query):

    embedding = generate_embedding(query)

    results = search(embedding)

    return results