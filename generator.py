# src/generator.py
import random
import json
import os
from datetime import datetime, timedelta
from src.utils import save_json, ensure_dir, timestamp_now

DATA_DIR = "data"
ensure_dir(DATA_DIR)

def generate_nodes(n_nodes=80):
    nodes = []
    for i in range(n_nodes):
        node = {
            "node_id": f"node_{i:03d}",
            "ip_stub": f"10.{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(1,254)}",
            "bandwidth": random.choice([50,100,200,500,1000]) + random.random()*10,
            "uptime_days": random.randint(1,200),
            "is_exit": random.random() < 0.15,
            "is_guard": random.random() < 0.12,
            "fingerprint": [round(random.random(),3) for _ in range(6)]  # synthetic behavioral vector
        }
        nodes.append(node)
    return nodes

def generate_flows(nodes, n_flows=600, start_time=None):
    if start_time is None:
        start_time = datetime.utcnow()
    flows = []
    for f in range(n_flows):
        # pick entry (guard) node and exit node stochastically
        guard_candidates = [n for n in nodes if n["is_guard"]]
        exit_candidates = [n for n in nodes if n["is_exit"]]
        if not guard_candidates:
            guard_candidates = random.sample(nodes, max(1, len(nodes)//6))
        if not exit_candidates:
            exit_candidates = random.sample(nodes, max(1, len(nodes)//8))

        entry = random.choice(guard_candidates)
        exitn = random.choice(exit_candidates)
        # create intermediate hops
        n_hops = random.randint(3,6)
        middle = random.sample([n for n in nodes if n!=entry and n!=exitn], n_hops-2)
        path = [entry] + middle + [exitn]
        # build timestamp
        ts = start_time + timedelta(seconds=random.randint(0, 3600*24))
        duration = random.uniform(0.1, 5.0)  # seconds
        packet_count = random.randint(20,2000)
        flow = {
            "flow_id": f"flow_{f:05d}",
            "timestamp": ts.isoformat() + "Z",
            "duration": duration,
            "packet_count": packet_count,
            "path": [n["node_id"] for n in path],
            "entry_node": entry["node_id"],
            "exit_node": exitn["node_id"],
            "client_signature": [round(random.random(),3) for _ in range(4)]  # synthetic client fingerprint
        }
        flows.append(flow)
    return flows

def main():
    random.seed(42)
    nodes = generate_nodes(n_nodes=80)
    flows = generate_flows(nodes, n_flows=800)
    save_json(nodes, os.path.join(DATA_DIR, "nodes.json"))
    save_json(flows, os.path.join(DATA_DIR, "flows.json"))
    print(f"Generated {len(nodes)} nodes and {len(flows)} flows in {DATA_DIR}/")

if __name__ == "__main__":
    main()
