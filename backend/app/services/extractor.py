import json
import asyncio
from typing import List
from app.services.llm_service import generate_content_async
from app.schemas import ExtractionResult

EXTRACTION_PROMPT_TEMPLATE = """
You are an expert Knowledge Graph Extractor.
Analyze the following text and extract:
1. "entities": A list of distinct entities (e.g., PERSON, ORGANIZATION, LOCATION, EVENT, PRODUCT, CONCEPT, DATE).
2. "relations": A list of semantic relationships between these entities (e.g., founded_by, located_in, acquired_by).

Schema:
- entities: [{ "name": "string", "type": "string" }]
- relations: [{ "source": "string", "target": "string", "relationship": "string" }]

Rules:
- Return ONLY valid JSON.
- No markdown formatting.
- No explanations.
- Use canonical names for entities.
- If nothing found, return empty lists.

Text:
"""

async def extract_from_chunk(text: str) -> ExtractionResult:
    """
    Extracts entities and relations from a text chunk using Gemini.
    Retries once if JSON parsing fails.
    """
    prompt = EXTRACTION_PROMPT_TEMPLATE + text
    
    for attempt in range(2):
        response_text = await generate_content_async(prompt, temperature=0.0)
        
        # Clean potential markdown code blocks if the LLM ignores the rule
        cleaned_response = response_text.replace("```json", "").replace("```", "").strip()
        
        try:
            data = json.loads(cleaned_response)
            return ExtractionResult(**data)
        except (json.JSONDecodeError, ValueError) as e:
            if attempt == 0:
                print(f"JSON parsing failed, retrying... Error: {e}")
                continue # Retry
            else:
                print(f"Failed to parse extraction result after retry. Response: {cleaned_response[:100]}...")
                return ExtractionResult()
    
    return ExtractionResult()
