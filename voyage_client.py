"""
Voyage AI client for code embeddings
"""

import requests
from typing import List
from config import Config


class VoyageClient:
    """Client for Voyage AI embedding API"""

    def __init__(self, api_key: str = None):
        self.api_key = api_key or Config.VOYAGE_API_KEY
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        self.base_url = Config.VOYAGE_BASE_URL
        self.config = Config()

    def embed(self, texts: List[str]) -> List[List[float]]:
        """
        Generate embeddings for a batch of texts.

        Args:
            texts: List of text strings to embed

        Returns:
            List of embedding vectors (1024-dimensional for voyage-code-3)
        """
        if not texts:
            return []

        response = requests.post(
            f"{self.base_url}/embeddings",
            headers=self.headers,
            json={
                "input": texts,
                "model": self.config.VOYAGE_MODEL,
                "input_type": "document",
            },
        )
        response.raise_for_status()
        return [item["embedding"] for item in response.json()["data"]]

    def embed_chunks(
        self, chunks: List[str], batch_size: int = None, show_progress: bool = False
    ) -> List[List[float]]:
        """
        Embed chunks in batches to handle rate limits.

        Args:
            chunks: List of code chunks to embed
            batch_size: Number of embeddings per API call (default from config)
            show_progress: Print progress updates

        Returns:
            List of embedding vectors
        """
        batch_size = batch_size or self.config.BATCH_SIZE
        all_embeddings = []
        total_batches = (len(chunks) + batch_size - 1) // batch_size

        for i in range(0, len(chunks), batch_size):
            batch_num = (i // batch_size) + 1
            batch = chunks[i : i + batch_size]

            if show_progress:
                print(
                    f"  Embedding batch {batch_num}/{total_batches} ({len(batch)} chunks)..."
                )

            try:
                embeddings = self.embed(batch)
                all_embeddings.extend(embeddings)
            except requests.exceptions.HTTPError as e:
                print(f"  Error in batch {batch_num}: {e}")
                # Add zero vectors for failed batches to maintain indexing
                all_embeddings.extend(
                    [[0.0] * self.config.QDRANT_VECTOR_SIZE] * len(batch)
                )

            # Rate limiting delay
            if i + batch_size < len(chunks):
                import time

                time.sleep(self.config.API_DELAY)

        return all_embeddings
