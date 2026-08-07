
import chromadb
from pathlib import Path


class VectorStore:

    def __init__(self, database_path="chroma_db"):

        # Create database folder if it doesn't exist
        Path(database_path).mkdir(
            exist_ok=True
        )

        # Create persistent ChromaDB client
        self.client = chromadb.PersistentClient(
            path=database_path
        )

        # Create or open collection
        self.collection = self.client.get_or_create_collection(
            name="documents"
        )


    def add_documents(
        self,
        chunks,
        embeddings,
        document_name
    ):
        """
        Store document chunks and their embeddings
        in ChromaDB.
        """

        ids = [
            f"{document_name}_{i}"
            for i in range(len(chunks))
        ]

        metadatas = [
            {
                "source": document_name,
                "chunk": i
            }
            for i in range(len(chunks))
        ]

        self.collection.add(
            ids=ids,
            documents=chunks,
            embeddings=embeddings,
            metadatas=metadatas
        )


    def search(
        self,
        query_embedding,
        document_name,
        top_k=5
    ):
        """
        Search only inside the currently selected document.
        """

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k,
            where={
                "source": document_name
            },
            include=[
                "documents",
                "metadatas",
                "distances"
            ]
        )

        return results
