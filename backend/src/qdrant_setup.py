from qdrant_client import QdrantClient
from qdrant_client.http import models
import os
from typing import List, Dict, Any
from dotenv import load_dotenv

load_dotenv()

class QdrantSetup:
    def __init__(self):
        self.client = QdrantClient(
            url=os.getenv("QDRANT_URL", "http://localhost:6333"),
            api_key=os.getenv("QDRANT_API_KEY")
        )
        self.collection_name = "textbook_content"

    def create_collection(self):
        """Create the Qdrant collection for content embeddings"""
        try:
            # Check if collection already exists
            collections = self.client.get_collections()
            collection_names = [collection.name for collection in collections.collections]

            if self.collection_name not in collection_names:
                # Create collection with 1536 dimensions (for OpenAI embeddings)
                self.client.create_collection(
                    collection_name=self.collection_name,
                    vectors_config=models.VectorParams(
                        size=1536,  # OpenAI embedding dimension
                        distance=models.Distance.COSINE
                    )
                )

                # Create payload index for content_id to improve search performance
                self.client.create_payload_index(
                    collection_name=self.collection_name,
                    field_name="content_id",
                    field_schema=models.PayloadSchemaType.KEYWORD
                )

                print(f"Collection '{self.collection_name}' created successfully")
            else:
                print(f"Collection '{self.collection_name}' already exists")

        except Exception as e:
            print(f"Error creating Qdrant collection: {e}")
            raise

    def add_embedding(self, content_id: str, embedding: List[float], payload: Dict[str, Any]):
        """Add an embedding to the collection"""
        try:
            self.client.upsert(
                collection_name=self.collection_name,
                points=[
                    models.PointStruct(
                        id=content_id,
                        vector=embedding,
                        payload=payload
                    )
                ]
            )
        except Exception as e:
            print(f"Error adding embedding: {e}")
            raise

    def search_similar(self, query_embedding: List[float], limit: int = 5):
        """Search for similar content based on embedding"""
        try:
            results = self.client.search(
                collection_name=self.collection_name,
                query_vector=query_embedding,
                limit=limit,
                with_payload=True
            )
            return results
        except Exception as e:
            print(f"Error searching embeddings: {e}")
            raise

# Initialize the Qdrant setup
if __name__ == "__main__":
    qdrant_setup = QdrantSetup()
    qdrant_setup.create_collection()