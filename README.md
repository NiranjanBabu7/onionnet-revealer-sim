# OnionNet Revealer — Simulated Demo (VS Code friendly)

**Important safety note:** This project uses **synthetic** TOR-like data only. It does **not** connect to the TOR network and is intended for demonstration, research, and law-enforcement tabletop exercises only.

## Setup
1. Create venv and activate
2. `pip install -r requirements.txt`
3. Run:
   - `python src/generator.py`
   - `python src/temporal_graph.py`
   - `python src/embedding.py`
   - `python src/ai_engine.py`
4. Launch UI:
   - `streamlit run src/visualizer.py`

## What each script does
- `generator.py` — creates synthetic nodes + flows
- `temporal_graph.py` — builds a temporal graph from flows
- `embedding.py` — computes random-walk based embeddings
- `ai_engine.py` — trains a Siamese network to score node pairs (simulated)
- `visualizer.py` — Streamlit app to inspect flows and compute confidence
- `report_gen.py` — export JSON / PDF forensic-style reports

## Deliverables for Hackathon
- Present UI from `visualizer.py`
- Export a sample JSON/PDF report from the UI
- Include a short paper describing methodology, evaluation on synthetic datasets, and ethical/legal considerations
