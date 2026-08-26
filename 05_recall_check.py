#!/usr/bin/env python3
import argparse, csv, json
from common import *

BOUNDARY_REQUIRED = {"PriViT", "PrivCirNet", "SHARK"}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--require-boundary-recall", action="store_true")
    args = ap.parse_args()

    p = ART / "04_matched_snapshot_candidates.csv"
    with p.open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    by_name = {}
    for r in rows:
        name = r.get("canonical_name")
        if name:
            by_name.setdefault(name, []).append(r)

    snapshot = load_snapshot()
    report = []
    for s in snapshot:
        name = s["canonical_name"]
        hits = by_name.get(name, [])
        provenance = ";".join(sorted({
            x for h in hits for x in (h.get("provenance") or "").split(";") if x
        }))
        report.append({
            "canonical_name": name,
            "snapshot_status": s["snapshot_status"],
            "recovered_live": "yes" if hits else "no",
            "provenance": provenance,
        })

    out = ART / "05_recall_report.csv"
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["canonical_name","snapshot_status","recovered_live","provenance"])
        w.writeheader()
        w.writerows(report)

    recovered = {r["canonical_name"] for r in report if r["recovered_live"] == "yes"}
    missing = [r["canonical_name"] for r in report if r["recovered_live"] == "no"]
    boundary_missing = sorted(BOUNDARY_REQUIRED - recovered)

    summary = {
        "studied_snapshot_unique": len(snapshot),
        "current_table5_count": sum("current_table5" in r["snapshot_status"] for r in snapshot),
        "recommended_add_count": sum("recommended_add" in r["snapshot_status"] for r in snapshot),
        "recovered_count": len(recovered),
        "missing": missing,
        "boundary_required": sorted(BOUNDARY_REQUIRED),
        "boundary_missing": boundary_missing,
        "generated_at": now_iso(),
    }
    (ART / "05_recall_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")

    print(json.dumps(summary, indent=2))
    if args.require_boundary_recall and boundary_missing:
        raise SystemExit("FAIL: generic/supplementary discovery did not independently recover: " + ", ".join(boundary_missing))

if __name__ == "__main__":
    main()
