# src/temporal_graph.py
import networkx as nx
import os
from src.utils import load_json, save_pickle, ensure_dir
from datetime import datetime
import numpy as np

DATA_DIR = "data"
OUT = os.path.join(DATA_DIR, "graph.pkl")
ensure_dir(DATA_DIR)

def build_graph(nodes_file=os.path.join(DATA_DIR, "nodes.json"),
                flows_file=os.path.join(DATA_DIR, "flows.json"),
                out_file=OUT):
    nodes = load_json(nodes_file)
    flows = load_json(flows_file)

    G = nx.DiGraph()
    # add nodes with attributes
    for n in nodes:
        G.add_node(n["node_id"], **{
            "bandwidth": n["bandwidth"],
            "uptime_days": n["uptime_days"],
            "is_exit": n["is_exit"],
            "is_guard": n["is_guard"],
            "fingerprint": n["fingerprint"]
        })

    # For each flow, add timestamped edges (path sequence)
    for flow in flows:
        ts = datetime.fromisoformat(flow["timestamp"].replace("Z",""))
        path = flow["path"]
        # create edges with timestamps and weights based on packet_count/duration
        for i in range(len(path)-1):
            u, v = path[i], path[i+1]
            w = float(flow["packet_count"]) / max(1.0, flow["duration"])
            # attach a list of timestamps/weights to each edge
            if G.has_edge(u, v):
                G[u][v]["observations"].append({"ts": ts.isoformat(), "weight": w, "flow": flow["flow_id"]})
                G[u][v]["count"] += 1
            else:
                G.add_edge(u, v, observations=[{"ts": ts.isoformat(), "weight": w, "flow": flow["flow_id"]}], count=1)
    # compute simple node-level temporal stats
    for n in G.nodes():
        obs_counts = sum([G[u][v]["count"] for u,v in G.out_edges(n)]) if G.out_edges(n) else 0
        G.nodes[n]["out_obs_count"] = obs_counts

    save_pickle(G, out_file)
    print(f"Saved graph to {out_file}")
    return G

if __name__ == "__main__":
    build_graph()
