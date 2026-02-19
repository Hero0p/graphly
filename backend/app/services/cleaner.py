import re

def clean_text(text: str) -> str:
    """
    Cleans the input text by removing excessive whitespace and common noise.
    """
    if not text:
        return ""

    # Replace multiple newlines with a single newline
    text = re.sub(r'\n+', '\n', text)
    
    # Replace multiple spaces with a single space (preserving newlines)
    text = re.sub(r'[ \t]+', ' ', text)
    
    # Strip leading/trailing whitespace
    text = text.strip()
    
    return text
