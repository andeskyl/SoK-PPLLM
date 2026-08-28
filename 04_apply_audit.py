#!/usr/bin/env python3
import csv
from common import *

def load_boundary():
    with (ROOT / "data" / "boundary_decisions.csv").open(encoding="utf-8") as f:
        return {r["canonical_name"]: r for r in csv.DictReader(f)}

def main():
    candidates_path = ART / "03_candidates_dedup.csv"
    with candidates_path.open(encoding="utf-8") as f:
        candidates = list(csv.DictReader(f))

    snapshot = {r["canonical_name"]: r for r in load_snapshot()}
    boundary = load_boundary()

    matched = []
    new = []
    for c in candidates:
        name = c.get("matched_snapshot_name") or ""
        if name:
            row = dict(c)
            row["canonical_name"] = name
            row["snapshot_status"] = snapshot[name]["snapshot_status"]
            if name in boundary:
                for k in ("R","C","A","F","T","S","decision","rationale"):
                    row[k] = boundary[name].get(k, "")
            else:
                # V is mechanically determined by the publication route.
                row["R"] = c.get("R", "")
                for k in ("C","A","F","T","S"):
                    row[k] = ""
                row["decision"] = "TODO"
                row["rationale"] = "Incumbent must be re-screened under CAFTS; no grandfathering."
            matched.append(row)
        else:
            row = dict(c)
            row.update({
                "canonical_name":"",
                "snapshot_status":"",
                "R": c.get("R", ""),
                "C":"","A":"","F":"","T":"","S":"",
                "decision":"TODO",
                "rationale":"Admissible-route live candidate; human CAFTS screening required, including material-distinctness assessment under F."
            })
            new.append(row)

    fields = FIELDS + [
        "matched_snapshot_name","snapshot_match_score","canonical_name",
        "snapshot_status","C","A","F","T","S","decision","rationale"
    ]
    for path, rows in [
        (ART / "04_matched_snapshot_candidates.csv", matched),
        (ART / "04_new_review_queue.csv", new),
    ]:
        with path.open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
            w.writeheader()
            w.writerows(rows)

    print(f"Matched snapshot candidates: {len(matched)}")
    print(f"New admissible-route review candidates: {len(new)}")
    print("Outside-primary peer-reviewed/unknown works are retained separately as context and are not sent to CAFTS screening.")

if __name__ == "__main__":
    main()
