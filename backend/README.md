# Graphly Backend

Graphly is a knowledge graph extraction platform that processes URLs or raw text to generate structured graph data (nodes and edges) using Google Gemini.

## Features
- URL Scraping (Trafilatura)
- Text Cleaning & Chunking (Tiktoken)
- Entity & Relation Extraction (Google Gemini)
- Fuzzy Entity Resolution (RapidFuzz)
- Graph Construction (NetworkX)

## Requirements
- Python 3.11+
- Google Gemini API Key

## Setup
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   *Note: You may need to download a spaCy model if utilized:*
   ```bash
   python -m spacy download en_core_web_sm
   ```

2. Set environment variables:
   Create a `.env` file or export:
   ```bash
   export GEMINI_API_KEY="your_api_key_here"
   ```

## Running
Start the server:
```bash
uvicorn app.main:app --reload
```

## API Usage

### Health Check
```bash
curl http://localhost:8000/health
```

### Process URL
```bash
curl -X POST "http://localhost:8000/process/url" \
     -H "Content-Type: application/json" \
     -d '{"url": "https://example.com/some-article"}'
```

### Process Text
```bash
curl -X POST "http://localhost:8000/process/text" \
     -H "Content-Type: application/json" \
     -d '{"text": "Apple was founded by Steve Jobs in Cupertino."}'
```
