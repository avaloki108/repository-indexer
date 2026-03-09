"""
Qdrant vector database client
"""

from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct, Filter, FieldCondition, MatchValue
from typing import List, Dict, Any, Optional
from config import Config


class QdrantManager:
    """Manager for Qdrant vector database operations"""

    def __init__(self, url: str = None):
        self.client = QdrantClient(url=url or Config.QDRANT_URL)
        self.collection_name = Config.QDRANT_COLLECTION_NAME
        self.config = Config()

    def create_collection(self):
        """Create collection only if it does not exist; never wipe existing data."""
        if not self.client.collection_exists(self.collection_name):
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(
                    size=self.config.QDRANT_VECTOR_SIZE, distance=Distance.COSINE
                ),
            )
            print(f"  Collection '{self.collection_name}' created")
        else:
            print(f"  Collection '{self.collection_name}' already exists (reusing)")

    def upsert_points(self, points: List[PointStruct]):
        """Insert or update points in collection."""
        # Upsert in batches to avoid payload size limits
        batch_size = 100
        for i in range(0, len(points), batch_size):
            batch = points[i : i + batch_size]
            self.client.upsert(collection_name=self.collection_name, points=batch)
        print(f"  Upserted {len(points)} points")

    def search(
        self,
        query_vector: List[float],
        limit: int = 10,
        score_threshold: float = 0.0,
        query_filter: Optional[Filter] = None,
    ) -> List[Dict[str, Any]]:
        """
        Search for similar code.

        Args:
            query_vector: Query embedding vector
            limit: Maximum number of results
            score_threshold: Minimum similarity score
            query_filter: Optional payload filter (e.g. exclude type=call_edge, or has_external_call=true)

        Returns:
            List of search results with payloads
        """
        response = self.client.query_points(
            collection_name=self.collection_name,
            query=query_vector,
            limit=limit,
            score_threshold=score_threshold,
            with_payload=True,
            query_filter=query_filter,
        )
        return response.points if response.points else []

    def scroll(
        self,
        scroll_filter: Optional[Filter] = None,
        limit: int = 10000,
    ) -> List[Dict[str, Any]]:
        """
        Scroll over points in the collection, optionally filtered.

        Args:
            scroll_filter: Optional payload filter (e.g. type=call_edge)
            limit: Maximum points to return

        Returns:
            List of points (id, payload)
        """
        points, _ = self.client.scroll(
            collection_name=self.collection_name,
            scroll_filter=scroll_filter,
            limit=limit,
            with_payload=True,
        )
        return list(points) if points else []

    def get_collection_info(self):
        """Get information about the collection."""
        return self.client.get_collection(self.collection_name)

    def delete_collection(self):
        """Delete the collection."""
        self.client.delete_collection(self.collection_name)
        print(f"  Collection '{self.collection_name}' deleted")
