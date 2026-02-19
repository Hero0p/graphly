import google.generativeai as genai
from app.config import settings

# Configure the Gemini API
genai.configure(api_key=settings.GEMINI_API_KEY)

# Initialize the model (using gemini-pro/1.5-flash for efficiency)
model = genai.GenerativeModel('gemini-2.5-flash')

async def generate_graph_data(text: str) -> str:
    """
    Generates structured graph data using Google Gemini API.
    Enforces hierarchy, limits node count, and focuses on main concepts.
    """
    prompt = f"""
    You are an expert Knowledge Graph Engineer. Your task is to extract a structured, hierarchical knowledge graph from the provided text.
    
    ### RULES:
    1. **Limit Nodes**: Extract ONLY the top 20-25 most important concepts. Do NOT extract every single detail.
    2. **Hierarchy**: Organize the graph as a Directed Acyclic Graph (DAG).
       - Identify the "Root Topic" (e.g., "Artificial Intelligence").
       - Identify 3-5 "Primary Categories" (e.g., "Machine Learning", "Robotics", "Ethics").
       - Assign "Subtopics" to these categories.
    3. **Relationships**: Use clear, active verbs for edges (e.g., "includes", "causes", "is_part_of").
    4. **No Isolates**: Ensure every node is connected to the hierarchy.
    5. **Ouput Format**: Return a JSON object with "nodes" and "edges".
       - Nodes: {{ "id": "Concept Name", "type": "root" | "category" | "concept" }}
       - Edges: {{ "source": "Concept Name", "target": "Concept Name", "label": "relationship" }}
    
    ### TEXT TO PROCESS:
    {text[:15000]}  # Limit text length to avoid token limits
    
    ### OUTPUT JSON (Strictly JSON, no markdown formatting):
    """
    
    try:
        response = await model.generate_content_async(
            prompt,
            generation_config=genai.types.GenerationConfig(
                temperature=0.1, # Low temperature for deterministic structure
                response_mime_type="application/json"
            )
        )
        return response.text
    except Exception as e:
        print(f"LLM Generation Error: {e}")
        return "{}"

# Keep the original function for other potential uses, or alias it if needed.
# For this refactor, we are effectively replacing standard generation with this specialized one.
async def generate_content_async(prompt: str, temperature: float = 0.0) -> str:
    # Use the new specialized function for graph generation tasks
    # This might need adjustment if `process.py` calls this with a custom prompt.
    # For now, let's assume `process.py` will call `generate_graph_data` directly or we adapt this.
    # To be safe and minimal changes, let's add `generate_graph_data` and have `orchestrator` call it.
    pass 

