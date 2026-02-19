from typing import List, Optional
from pydantic import BaseModel, HttpUrl

# --- API Request Models ---
class ProcessUrlRequest(BaseModel):
    url: HttpUrl

class ProcessTextRequest(BaseModel):
    text: str

# --- Internal Extraction Models ---
class Entity(BaseModel):
    name: str
    type: str

class Relation(BaseModel):
    source: str
    target: str
    relationship: str

class ExtractionResult(BaseModel):
    entities: List[Entity] = []
    relations: List[Relation] = []

# --- Graph Output Models ---
# --- Graph Output Models ---
class NodeData(BaseModel):
    id: str
    label: str
    type: str 
    weight: int = 1
    parent: Optional[str] = None
    color: Optional[str] = None

class EdgeData(BaseModel):
    source: str
    target: str
    relationship: str
    # weight: int = 1 # Optional if not always present
    label: Optional[str] = None

class CyNode(BaseModel):
    data: NodeData

class CyEdge(BaseModel):
    data: EdgeData

class GraphElements(BaseModel):
    nodes: List[CyNode]
    edges: List[CyEdge]

class Cluster(BaseModel):
    id: str
    label: str
    color: str

class GraphOutput(BaseModel):
    layout: str
    root: str
    clusters: List[Cluster]
    elements: GraphElements
