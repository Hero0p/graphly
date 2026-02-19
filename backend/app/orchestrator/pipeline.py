import asyncio
from typing import List, Optional
from fastapi import HTTPException

from app.schemas import GraphOutput, ExtractionResult, Entity, Relation
from app.services import scraper, cleaner, chunker, extractor, resolver, graph_builder

class PipelineOrchestrator:
    async def run(self, text: Optional[str] = None, url: Optional[str] = None) -> GraphOutput:
        if url:
            # For URL, we might still want to scrape, but we need to feed it to the new graph generator
            # The previous scraper/cleaner/chunker might be too granular if we want a holistic view for the prompt
            # However, for now, let's keep the scraping and cleaning, but pass the FULL text to the new generator
            # instead of chunking and extracting small entities.
            raw_text = scraper.scrape_url(url)
            if not raw_text:
                raise HTTPException(status_code=400, detail="Failed to scrape URL or content is empty.")
            cleaned_text = cleaner.clean_text(raw_text)
        elif text:
            cleaned_text = cleaner.clean_text(text)
        else:
            raise HTTPException(status_code=400, detail="No input provided.")

        if not cleaned_text:
            raise HTTPException(status_code=400, detail="Text is empty after cleaning.")

        # NEW PIPELINE: Direct to LLM for Graph Generation -> Graph Optimizer
        
        # 1. Generate Graph Data (LLM)
        from app.services.llm_service import generate_graph_data
        import json
        
        graph_json_str = await generate_graph_data(cleaned_text)
        try:
            graph_data = json.loads(graph_json_str)
        except json.JSONDecodeError:
            # Fallback or empty graph
            print("Failed to decode JSON from LLM")
            graph_data = {"nodes": [], "edges": []}

        nodes = graph_data.get("nodes", [])
        edges = graph_data.get("edges", [])

        # 2. Optimize Graph
        from app.services.graph_optimizer import graph_optimizer
        
        optimized_graph = graph_optimizer.process_graph(nodes, edges)

        return optimized_graph

# Global instance
orchestrator = PipelineOrchestrator()
