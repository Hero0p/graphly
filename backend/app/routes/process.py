from fastapi import APIRouter, HTTPException
from app.schemas import ProcessUrlRequest, ProcessTextRequest, GraphOutput
from app.orchestrator.pipeline import orchestrator

router = APIRouter()

@router.post("/process/url", response_model=GraphOutput)
async def process_url(request: ProcessUrlRequest):
    """
    Process a URL to extract a knowledge graph.
    """
    try:
        return await orchestrator.run(url=str(request.url))
    except Exception as e:
        # In production, log the full exception
        print(f"Error processing URL: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/process/text", response_model=GraphOutput)
async def process_text(request: ProcessTextRequest):
    """
    Process raw text to extract a knowledge graph.
    """
    try:
        return await orchestrator.run(text=request.text)
    except Exception as e:
        print(f"Error processing text: {e}")
        raise HTTPException(status_code=500, detail=str(e))
