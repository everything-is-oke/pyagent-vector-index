"""Vector database manager for semantic search with support for FAISS, Pinecone, Qdrant, and ChromaDB backends"""

from .core import VectorIndex

__all__ = ["VectorIndex"]
__version__ = "1.0.0"
