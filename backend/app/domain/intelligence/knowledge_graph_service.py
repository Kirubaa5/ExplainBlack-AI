import networkx as nx
from typing import List, Dict, Any

class KnowledgeGraphService:
    def __init__(self, concepts_data: List[Dict[str, Any]], prerequisites_data: List[Dict[str, Any]]):
        self.graph = nx.DiGraph()
        for c in concepts_data:
            self.graph.add_node(c["concept_id"], label=c.get("definition", ""))
        for p in prerequisites_data:
            self.graph.add_edge(p["prerequisite_id"], p["concept_id"])

    def validate_graph(self) -> bool:
        return nx.is_directed_acyclic_graph(self.graph)

    def get_topological_order(self) -> List[str]:
        if not self.validate_graph():
            raise ValueError("Knowledge graph contains cycles!")
        return list(nx.topological_sort(self.graph))

    def get_graph_contract(self) -> Dict[str, Any]:
        nodes = [{"id": n, "label": self.graph.nodes[n].get("label", ""), "status": "NOT_ASSESSED"} for n in self.graph.nodes]
        edges = [{"source": u, "target": v} for u, v in self.graph.edges]
        return {
            "nodes": nodes,
            "edges": edges,
            "confirmed_gaps": [],
            "unassessed_prerequisites": [],
            "recommended_learning_path": self.get_topological_order() if self.validate_graph() else []
        }
