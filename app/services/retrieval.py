import json

def load_catalog(path="app/data/shl_catalog.json"):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)