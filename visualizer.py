# src/visualizer.py

import sys
import os
import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt

# ===== Fix Module Path =====
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# ===== Imports =====
from src.utils import load_pickle, save_pickle, load_json, save_json
from src.ai_engine import load_model_and_score, generate_dummy_embeddings, generate_dummy_flows
from src.temporal_graph import build_graph

# ===== Paths =====
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(PROJECT_ROOT, "data")
MODEL_DIR = os.path.join(PROJECT_ROOT, "models")
OUTPUT_DIR = os.path.join(PROJECT_ROOT, "sample_output")

G_PICKLE = os.path.join(DATA_DIR, "graph.pkl")
EMB_PICKLE = os.path.join(DATA_DIR, "embeddings.pkl")
FLOWS_JSON = os.path.join(DATA_DIR, "flows.json")
MODEL_PATH = os.path.join(MODEL_DIR, "siamese.pth")

# ===== Ensure data exists =====
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(MODEL_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

if not os.path.exists(EMB_PICKLE):
    generate_dummy_embeddings(num_nodes=100, dim=64, save_path=EMB_PICKLE)

if not os.path.exists(FLOWS_JSON):
    generate_dummy_flows(num_flows=50, num_nodes=100, save_path=FLOWS_JSON)

# ===== Streamlit Config =====
st.set_page_config(layout="wide", page_title="OnionNet Revealer (Simulated Demo)")

# ===== Cached Data Loaders =====
@st.cache_data(ttl=0)  # ttl=0 ensures reload on each run
def load_graph():
    if not os.path.exists(G_PICKLE):
        build_graph()
    return load_pickle(G_PICKLE)

@st.cache_data(ttl=0)
def load_embeddings():
    return load_pickle(EMB_PICKLE)

@st.cache_data(ttl=0)
def load_flows():
    return load_json(FLOWS_JSON)

# ===== Load Data =====
G = load_graph()
emb = load_embeddings()
flows = load_flows()

# ===== Page Title =====
st.title("OnionNet Revealer — Simulated Demo")
st.markdown("**Note:** This demo uses synthetic data only (no connection to TOR).")

# ===== Layout Columns =====
col1, col2 = st.columns([2, 1])

# ===== Left Column: Graph + Flow Inspector =====
with col1:
    st.subheader("Network Topology (sample)")
    sample_nodes = list(G.nodes())[:30]
    H = G.subgraph(sample_nodes).to_undirected()
    fig, ax = plt.subplots(figsize=(8, 6))
    pos = nx.spring_layout(H, seed=42)
    nx.draw_networkx_nodes(
        H, pos,
        node_size=[50 + H.nodes[n].get("out_obs_count", 0) for n in H.nodes()],
        ax=ax
    )
    nx.draw_networkx_edges(H, pos, alpha=0.4, ax=ax)
    nx.draw_networkx_labels(H, pos, font_size=6, ax=ax)
    ax.set_axis_off()
    st.pyplot(fig)

    st.subheader("Select Flow to Inspect")
    flow_ids = [f["flow_id"] for f in flows]
    sel = st.selectbox("Flow", flow_ids)
    selected_flow = next((f for f in flows if f["flow_id"] == sel), None)
    if selected_flow:
        st.json(selected_flow)

# ===== Right Column: Entry/Exit Estimation =====
with col2:
    st.subheader("Origin Estimation (Entry vs Exit)")
    node_list = list(emb.keys())  # Only nodes that have embeddings
    entry_node = st.selectbox("Pick Entry Node", node_list)
    exit_node = st.selectbox("Pick Exit Node", node_list)

    if st.button("Compute Confidence"):
        if entry_node in emb and exit_node in emb:
            score = load_model_and_score(emb[entry_node], emb[exit_node], model_path=MODEL_PATH)
            st.metric(label="Estimated Correlation Confidence", value=f"{score:.3f}")
            st.write("Interpretation: higher → model thinks entry/exit are correlated (simulated).")
        else:
            st.error("Embeddings missing for chosen nodes.")

# ===== Sidebar: Forensic Export =====
st.sidebar.title("Forensic Export")
if st.sidebar.button("Export Selected Flow Report (JSON)"):
    if selected_flow is None:
        st.error("No flow selected!")
    else:
        report = {
            "generated_at": st.time_input("timestamp") or "2025-11-06T00:00:00Z",
            "flow": selected_flow,
            "estimate": None
        }
        en = selected_flow["entry_node"]
        ex = selected_flow["exit_node"]
        if en in emb and ex in emb:
            score = load_model_and_score(emb[en], emb[ex], model_path=MODEL_PATH)
            report["estimate"] = {"entry": en, "exit": ex, "score": float(score)}
        else:
            report["estimate"] = {"entry": en, "exit": ex, "score": None}

        out_path = os.path.join(OUTPUT_DIR, f"report_{selected_flow['flow_id']}.json")
        save_json(report, out_path)
        st.write("Saved report to:", out_path)
        st.success("Report saved successfully!")

st.sidebar.markdown("---")
st.sidebar.write("Model and data files are local in the `data/` and `models/` folders.")
st.sidebar.write("Use 'Compute Confidence' to demonstrate model scoring of node pairs.")



