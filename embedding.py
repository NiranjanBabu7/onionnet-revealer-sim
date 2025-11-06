# src/embedding.py
import networkx as nx
import random
import os
import numpy as np
from gensim.models import Word2Vec
from src.utils import load_pickle, save_pickle, ensure_dir

DATA_DIR = "data"
G_PICKLE = os.path.join(DATA_DIR, "graph.pkl")
EMB_PICKLE = os.path.join(DATA_DIR, "embeddings.pkl")
ensure_dir(DATA_DIR)

def generate_random_walks(G, num_walks=10, walk_length=40):
    nodes = list(G.nodes())
    walks = []
    for _ in range(num_walks):
        random.shuffle(nodes)
        for node in nodes:
            walk = [node]
            current = node
            for _ in range(walk_length-1):
                neighbors = list(G.successors(current))
                if not neighbors:
                    break
                current = random.choice(neighbors)
                walk.append(current)
            if len(walk) > 1:
                walks.append(walk)
    return walks

def train_embeddings(walks, emb_size=64, window=5, epochs=10):
    # gensim Word2Vec accepts sequences of strings
    model = Word2Vec(sentences=walks, vector_size=emb_size, window=window, min_count=1, sg=1, workers=1, epochs=epochs)
    return model

def build_embeddings(graph_path=G_PICKLE, out_path=EMB_PICKLE):
    G = load_pickle(graph_path)
    walks = generate_random_walks(G, num_walks=20, walk_length=30)
    model = train_embeddings(walks, emb_size=64, epochs=20)
    embeddings = {}
    for node in G.nodes():
        embeddings[node] = model.wv[node]
    save_pickle(embeddings, out_path)
    print(f"Saved embeddings to {out_path}")
    return embeddings

if __name__ == "__main__":
    build_embeddings()
