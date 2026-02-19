import networkx as nx
from networkx.algorithms import community
import rapidfuzz

class GraphOptimizer:
    def __init__(self):
        pass

    def prune_graph(self, G: nx.Graph, max_nodes: int = 30) -> nx.Graph:
        """
        Prunes the graph to keep only the most important nodes.
        Steps:
        1. Rank nodes by degree centrality.
        2. Keep top N nodes.
        3. Remove isolates.
        """
        if G.number_of_nodes() <= max_nodes:
            return G

        # Rank by degree centrality
        centrality = nx.degree_centrality(G)
        sorted_nodes = sorted(centrality.items(), key=lambda x: x[1], reverse=True)
        
        # Keep top max_nodes
        top_nodes = {node for node, _ in sorted_nodes[:max_nodes]}
        G_pruned = G.subgraph(top_nodes).copy()
        
        # Remove isolates
        G_pruned.remove_nodes_from(list(nx.isolates(G_pruned)))
        
        return G_pruned

    def enforce_hierarchy(self, G: nx.DiGraph) -> nx.DiGraph:
        """
        Enforce a Directed Acyclic Graph (DAG) structure.
        Removes cycles and ensures a top-down flow.
        """
        if nx.is_directed_acyclic_graph(G):
            return G
            
        # Remove cycles using feedback arc set (approximate)
        try:
            cycles = list(nx.simple_cycles(G))
            for cycle in cycles:
                if len(cycle) > 1:
                    # Break the cycle by removing the weakest edge (random for now if unweighted)
                    u, v = cycle[0], cycle[1]
                    if G.has_edge(u, v):
                        G.remove_edge(u, v)
        except Exception:
            # Fallback: Minimum Spanning Tree (converted to directed)
            # This is a drastic simplification if cycle removal fails
            pass
            
        return G

    def cluster_nodes(self, G: nx.Graph):
        """
        Detects communities and assigns cluster IDs.
        Returns a dictionary mapping node -> cluster_id.
        """
        # Convert to undirected for community detection if needed
        G_undirected = G.to_undirected()
        communities = community.greedy_modularity_communities(G_undirected)
        
        node_clusters = {}
        for i, comm in enumerate(communities):
            for node in comm:
                node_clusters[node] = i
                
        return node_clusters

    def process_graph(self, nodes, edges, max_nodes=30):
        """
        Main pipeline:
        1. Construct NetworkX graph
        2. Prune
        3. Cluster
        4. Enforce Hierarchy (DAG)
        5. Format output
        """
        G = nx.DiGraph()
        for node in nodes:
            G.add_node(node['id'], **node)
        for edge in edges:
            G.add_edge(edge['source'], edge['target'], **edge)

        # 1. Prune
        G = self.prune_graph(G, max_nodes)
        
        # 2. Cluster (on undirected view, then apply to directed)
        clusters = self.cluster_nodes(G)
        
        # 3. Enforce Hierarchy
        G = self.enforce_hierarchy(G)

        # 4. Format Output
        output_nodes = []
        output_edges = []
        graph_clusters = []

        # Create cluster objects
        unique_cluster_ids = set(clusters.values())
        cluster_colors = {}
        for cid in unique_cluster_ids:
            color = "#3B82F6" # Default blue
            # dynamic color assignment could go here if we had a palette
            # For now, let's just cycle a few colors or keep it simple
            palette = ["#3B82F6", "#10B981", "#F59E0B", "#EF4444", "#8B5CF6"]
            color = palette[cid % len(palette)]
            cluster_colors[cid] = color
            
            graph_clusters.append({
                "id": f"cluster_{cid}",
                "label": f"Group {cid+1}",
                "color": color
            })

        for node_id, data in G.nodes(data=True):
            cid = clusters.get(node_id, 0)
            data['parent'] = f"cluster_{cid}"
            data['color'] = cluster_colors.get(cid, "#3B82F6")
            # Ensure label exists, default to ID if not
            if 'label' not in data:
                data['label'] = str(node_id)
            output_nodes.append({"data": data})

        for u, v, data in G.edges(data=True):
            # Ensure relationship/label exists
            if 'relationship' not in data:
                 data['relationship'] = "related_to" # Default
            if 'label' not in data:
                 data['label'] = data['relationship']
            
            output_edges.append({"data": {"source": u, "target": v, **data}})

        return {
            "layout": "dagre",
            "root": "Main Topic", # Needs to be determined dynamically or passed
            "clusters": graph_clusters,
            "elements": {
                "nodes": output_nodes,
                "edges": output_edges
            }
        }

graph_optimizer = GraphOptimizer()
