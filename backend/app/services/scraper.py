import trafilatura

def scrape_url(url: str) -> str | None:
    """
    Downloads and extracts the main text content from a URL.
    Returns the extracted text or None if extraction fails.
    """
    downloaded = trafilatura.fetch_url(url)
    if not downloaded:
        return None
    
    # Extract text settings: disable comments, tables, and other noise
    text = trafilatura.extract(
        downloaded, 
        include_comments=False, 
        include_tables=False, 
        no_fallback=False
    )
    return text
