import networkx as nx
from typing import List
from app.schemas import ExtractionResult, GraphOutput, CyNode, CyEdge, NodeData, EdgeData, GraphElements, Cluster

def build_graph(data: ExtractionResult) -> GraphOutput:
    """
    Constructs a NetworkX graph from entities and relations and converts it to the output schema.
    Calculates weights based on frequency of occurrence.
    """
    G = nx.DiGraph()

    # 1. Add Nodes
    for entity in data.entities:
        G.add_node(entity.name, type=entity.type, weight=1)

    # 2. Add Edges
    for rel in data.relations:
        if G.has_edge(rel.source, rel.target):
            # Increment weight if edge exists
            G[rel.source][rel.target]['weight'] += 1
        else:
            G.add_edge(rel.source, rel.target, relationship=rel.relationship, weight=1)

    # 3. Update Node Weights based on degree
    for node in G.nodes():
        G.nodes[node]['weight'] = G.degree(node)

    # 4. Convert to Output Schema
    # Note: This basic builder doesn't have the sophisticated clustering of the optimizer.
    # If the pipeline uses this fallback, we provide a basic flat structure.
    
    output_nodes = []
    for node, attrs in G.nodes(data=True):
        output_nodes.append(CyNode(
            data=NodeData(
                id=node,
                label=node,
                type=attrs.get("type", "UNKNOWN"),
                weight=attrs.get("weight", 1)
            )
        ))

    output_edges = []
    for source, target, attrs in G.edges(data=True):
        output_edges.append(CyEdge(
            data=EdgeData(
                source=source,
                target=target,
                relationship=attrs.get("relationship", "related_to"),
                label=attrs.get("relationship", "related_to")
            )
        ))

    # Basic/Empty clusters for this fallback path
    return GraphOutput(
        layout="dagre",
        root="Knowledge Graph",
        clusters=[],
        elements=GraphElements(nodes=output_nodes, edges=output_edges)
    )
