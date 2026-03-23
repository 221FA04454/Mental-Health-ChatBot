import chromadb
from chromadb.utils import embedding_functions
import uuid
import os

# Initialize ChromaDB once at the module level
# Data is persisted in the './chroma_db' directory
db_path = os.path.join(os.getcwd(), "chroma_db")
client = chromadb.PersistentClient(path=db_path)

# Use a standard, high-speed sentence transformer for embeddings
sentence_transformer_ef = embedding_functions.SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")

# Create or get the collection for our memories
collection = client.get_or_create_collection(
    name="chat_memory",
    embedding_function=sentence_transformer_ef
)

def store_message(session_id: str, user_input: str, bot_reply: str):
    """
    Saves a conversation turn into vector memory.
    """
    if not user_input or not bot_reply:
        return

    memory_text = f"User: {user_input} | Bot: {bot_reply}"
    memory_id = str(uuid.uuid4())
    
    collection.add(
        ids=[memory_id],
        documents=[memory_text],
        metadatas=[{"session_id": session_id}]
    )

def get_context(session_id: str, query: str, n_results: int = 3) -> str:
    """
    Retrieves the most semantically relevant context from past messages.
    """
    if not query:
        return ""

    try:
        results = collection.query(
            query_texts=[query],
            n_results=n_results,
            where={"session_id": session_id}
        )
        
        if not results or not results['documents'] or not results['documents'][0]:
            return ""
            
        context = "\n".join(results['documents'][0])
        return f"\nPast Relevant context:\n{context}\n"
    except Exception as e:
        print(f"Memory Query Error: {e}")
        return ""
