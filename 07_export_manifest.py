#!/usr/bin/env python3
import csv, json
from common import *

def main():
    cfg = load_config()

    manifest = {
        "default_freeze": cfg["default_freeze"],
        "freezes": cfg["freezes"],
        "primary_venues": cfg["primary_venues"],
        "context_only_venue_examples": cfg.get("context_only_venue_examples", []),
        "queries": cfg["queries"],
        "survey_seeds": cfg["survey_seeds"],
        "eligibility_predicate": "V AND C AND T AND I AND A AND D",
        "V_rule": {
            "primary_peer_reviewed": "eligible publication route",
            "preprint_supplement": "eligible publication route subject to C/T/I/A/D",
            "outside_primary_context": "context-only",
            "outside_primary_or_unknown": "context-only",
        },
        "generated_at": now_iso(),
    }
    (ART / "07_methodology_manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    sources = [
        ART / "04_matched_snapshot_candidates.csv",
        ART / "04_new_review_queue.csv",
        ART / "03_contextual_outside_primary.csv",
    ]
    rows = []
    for src in sources:
        if not src.exists():
            continue
        with src.open(encoding="utf-8") as f:
            for r in csv.DictReader(f):
                rr = dict(r)
                rr["ledger_source"] = src.name
                rows.append(rr)

    if rows:
        fields = []
        for r in rows:
            for k in r:
                if k not in fields:
                    fields.append(k)
        with (ART / "07_candidate_ledger.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
            w.writeheader()
            w.writerows(rows)

    print("Wrote methodology manifest and candidate ledger.")

if __name__ == "__main__":
    main()
