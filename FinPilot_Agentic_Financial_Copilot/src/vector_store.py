
import chromadb

from sentence_transformers import SentenceTransformer

from src.config import CHROMA_DIR, COLLECTION_NAME


model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)


client = chromadb.PersistentClient(
    path=str(CHROMA_DIR)
)


collection = client.get_or_create_collection(
    name=COLLECTION_NAME
)


def add_documents(chunks, source):

    embeddings = model.encode(
        chunks,
        normalize_embeddings=True
    ).tolist()

    ids = [
        f"{source}_{i}"
        for i in range(len(chunks))
    ]

    collection.upsert(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=[
            {"source": source, "chunk": i + 1}
            for i in range(len(chunks))
        ]
    )

    return len(chunks)


def search_documents(query, top_k=4):

    query_embedding = model.encode(
        [query],
        normalize_embeddings=True
    ).tolist()

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=min(top_k, collection.count())
    )

    output = []

    if not results["documents"]:
        return output

    for document, metadata in zip(
        results["documents"][0],
        results["metadatas"][0]
    ):

        output.append({
            "text": document,
            "source": metadata["source"],
            "chunk": metadata["chunk"]
        })

    return output
