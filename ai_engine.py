# src/ai_engine.py
import os
import random
import numpy as np
from src.utils import ensure_dir, load_pickle, save_pickle, load_json, save_json

# ===== Directories =====
DATA_DIR = "data"
MODEL_DIR = "models"
ensure_dir(DATA_DIR)
ensure_dir(MODEL_DIR)

EMB_PICKLE = os.path.join(DATA_DIR, "embeddings.pkl")
FLOWS_JSON = os.path.join(DATA_DIR, "flows.json")

# ==============================
# Simulated model scoring for demo
# ==============================
def load_model_and_score(nodeA_emb, nodeB_emb, model_path=None):
    """
    Simulated scoring function for demo purposes.
    Returns a float between 0.4 and 0.95 representing correlation confidence.
    """
    if nodeA_emb is not None and nodeB_emb is not None:
        seed = int(sum(nodeA_emb) + sum(nodeB_emb)) % 1000
        random.seed(seed)
    return round(random.uniform(0.4, 0.95), 3)

# ==============================
# Placeholder for training
# ==============================
def train_dummy():
    print("Training skipped — this is a simulated demo.")
    return None

# ==============================
# Generate dummy embeddings
# ==============================
def generate_dummy_embeddings(num_nodes=100, dim=64, save_path=EMB_PICKLE):
    """
    Generates zero-padded dummy embeddings for demonstration.
    """
    embeddings = {f"node_{i+1:03d}": np.random.rand(dim).tolist() for i in range(num_nodes)}
    save_pickle(embeddings, save_path)
    print(f"Dummy embeddings saved to {save_path}")
    return embeddings

# ==============================
# Generate dummy flows
# ==============================
def generate_dummy_flows(num_flows=50, num_nodes=100, save_path=FLOWS_JSON):
    """
    Generates dummy flows ensuring entry != exit.
    """
    embeddings = load_pickle(EMB_PICKLE)
    nodes = list(embeddings.keys())
    flows = []
    for i in range(num_flows):
        entry, exit = random.sample(nodes, 2)
        flow = {
            "flow_id": f"flow_{i+1}",
            "entry_node": entry,
            "exit_node": exit,
            "timestamp": "2025-11-06T00:00:00Z"
        }
        flows.append(flow)
    save_json(flows, save_path)
    print(f"Dummy flows saved to {save_path}")
    return flows

# ==============================
# Optional main for testing
# ==============================
if __name__ == "__main__":
    generate_dummy_embeddings()
    generate_dummy_flows()
    print("Demo AI engine setup complete.")
