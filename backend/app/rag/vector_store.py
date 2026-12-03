import chromadb
from langchain_chroma import Chroma

class VectorStore:
    def __init__(self, host, port, embedding, collection_name="luna"):
        self.embedding = embedding
        self.client = chromadb.HttpClient(host=host, port=port)
        self.db = Chroma(
            client=self.client,
            collection_name=collection_name,
            embedding_function=embedding,
            collection_metadata={"hnsw:space": "cosine"},
        )
        
    def add(self,chunks):
        return self.db.add_documents(chunks) 
    
    def load(self):
        return self.db

    def delete_by_document(self, document_id: int):
        self.db.delete(where={"document_id": document_id})

    def delete_by_bot(self, bot_id: int):
        self.db.delete(where={"bot_id": bot_id})