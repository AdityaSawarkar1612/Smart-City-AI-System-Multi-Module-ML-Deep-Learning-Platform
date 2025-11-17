from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import networkx as nx
import os
import osmnx as ox

router = APIRouter(prefix="/routing", tags=["Routing"])

GRAPH_PATH = "mumbai_graph.graphml"


# -------- Load graph once at startup --------
def load_graph():
    if not os.path.exists(GRAPH_PATH):
        print("Graph file missing:", GRAPH_PATH)
        return None

    print("Loading graph from GraphML...")

    try:
        # Load graph
        G = ox.load_graphml(GRAPH_PATH)

        # Always use ONLY the largest connected road network
        G = ox.utils_graph.get_largest_component(G, strongly=False)

        print("Graph loaded successfully!")
        print("Nodes:", len(G.nodes), "Edges:", len(G.edges))

        return G

    except Exception as e:
        print("ERROR loading graph:", e)
        return None



G = load_graph()


# -------- Request body schema --------
class RouteRequest(BaseModel):
    source_lat: float
    source_lng: float
    dest_lat: float
    dest_lng: float


# -------- API Route: compute shortest path --------
@router.post("/route")
def get_route(req: RouteRequest):

    if G is None:
        raise HTTPException(
            status_code=500,
            detail="City graph not loaded. Run data.py first."
        )

    try:
        # get nearest graph nodes
        src_node = ox.nearest_nodes(G, req.source_lng, req.source_lat)
        dst_node = ox.nearest_nodes(G, req.dest_lng, req.dest_lat)

        # shortest path
        path = nx.shortest_path(G, src_node, dst_node, weight="length")
        distance = nx.shortest_path_length(G, src_node, dst_node, weight="length")

        return {
            "path_nodes": path,
            "distance_meters": round(distance, 2)
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

