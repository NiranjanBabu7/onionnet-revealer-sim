# src/report_gen.py
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import os
import json
from src.utils import load_json, timestamp_now, ensure_dir
import textwrap

OUT_DIR = "sample_output"
ensure_dir(OUT_DIR)

def write_pdf(report_json_path, out_pdf_path=None):
    report = load_json(report_json_path)
    if not out_pdf_path:
        out_pdf_path = report_json_path.replace(".json", ".pdf")
    c = canvas.Canvas(out_pdf_path, pagesize=A4)
    width, height = A4
    x_margin = 40
    y = height - 50
    c.setFont("Helvetica-Bold", 14)
    c.drawString(x_margin, y, "OnionNet Revealer — Simulated Forensic Report")
    y -= 30
    c.setFont("Helvetica", 9)
    c.drawString(x_margin, y, f"Generated at: {report.get('generated_at')}")
    y -= 20
    c.setFont("Helvetica-Bold", 11)
    c.drawString(x_margin, y, "Flow:")
    y -= 16
    c.setFont("Helvetica", 9)
    flow = report.get("flow", {})
    for k in ["flow_id", "timestamp", "duration", "packet_count", "entry_node", "exit_node"]:
        txt = f"{k}: {flow.get(k)}"
        for line in textwrap.wrap(txt, 90):
            c.drawString(x_margin, y, line)
            y -= 12
    y -= 6
    c.setFont("Helvetica-Bold", 11)
    c.drawString(x_margin, y, "Estimated Correlation:")
    y -= 14
    est = report.get("estimate", {})
    if est:
        c.setFont("Helvetica", 9)
        c.drawString(x_margin, y, f"Entry: {est.get('entry')}")
        y -= 12
        c.drawString(x_margin, y, f"Exit : {est.get('exit')}")
        y -= 12
        c.drawString(x_margin, y, f"Score: {est.get('score')}")
        y -= 16
    c.setFont("Helvetica", 8)
    lines = [
        "Notes: This is a simulated forensic report created from synthetic data. It does NOT",
        "contain or analyze live TOR traffic. Intended for demonstration and research purposes only."
    ]
    for line in lines:
        c.drawString(x_margin, y, line)
        y -= 12
    c.showPage()
    c.save()
    print(f"Wrote PDF: {out_pdf_path}")
    return out_pdf_path

if __name__ == "__main__":
    # demonstration: pick the first JSON report
    files = [f for f in os.listdir(OUT_DIR) if f.endswith(".json")]
    if not files:
        print("No JSON reports found in sample_output/. Use the Streamlit UI to save one.")
    else:
        p = os.path.join(OUT_DIR, files[0])
        write_pdf(p)
