import tiktoken
from typing import List

def chunk_text(text: str, max_tokens: int = 2000, model_name: str = "gpt-4") -> List[str]:
    """
    Splits text into chunks that respect token limits using tiktoken.
    """
    if not text:
        return []

    try:
        encoding = tiktoken.encoding_for_model(model_name)
    except KeyError:
        encoding = tiktoken.get_encoding("cl100k_base")

    tokens = encoding.encode(text)
    total_tokens = len(tokens)
    
    chunks = []
    start = 0
    while start < total_tokens:
        end = min(start + max_tokens, total_tokens)
        chunk_tokens = tokens[start:end]
        chunk_text = encoding.decode(chunk_tokens)
        chunks.append(chunk_text)
        
        # Optional: Add overlap if needed, for now strict chunking
        start = end
        
    return chunks
