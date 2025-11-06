# src/utils.py
import os
import json
import pickle
from datetime import datetime

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def save_json(obj, path):
    ensure_dir(os.path.dirname(path) or ".")
    with open(path, "w") as f:
        json.dump(obj, f, indent=2, default=str)

def load_json(path):
    with open(path, "r") as f:
        return json.load(f)

def save_pickle(obj, path):
    ensure_dir(os.path.dirname(path) or ".")
    with open(path, "wb") as f:
        pickle.dump(obj, f)

def load_pickle(path):
    with open(path, "rb") as f:
        return pickle.load(f)

def timestamp_now():
    return datetime.utcnow().isoformat() + "Z"
