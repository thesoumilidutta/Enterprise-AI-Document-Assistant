from sentence_transformers import SentenceTransformer


class EmbeddingModel:

    def __init__(self):
        self.model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

    def generate_embeddings(self, texts):
        """
        Convert multiple text chunks into numerical embeddings.
        """

        embeddings = self.model.encode(
            texts,
            show_progress_bar=False
        )

        return embeddings.tolist()

    def generate_query_embedding(self, text):
        """
        Convert a user question into a numerical embedding.
        """

        embedding = self.model.encode(
            [text],
            show_progress_bar=False
        )

        return embedding[0].tolist()