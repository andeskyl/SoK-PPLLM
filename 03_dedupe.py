#!/usr/bin/env python3
import csv
from common import *

def dedupe_records(records):
    merged = {}
    for r in records:
        k = candidate_key(r)
        merged[k] = merge_record(merged[k], r) if k in merged else dict(r)

    canonical = {}
    leftovers = []
    for r in merged.values():
        name, score = match_snapshot_title(r.get("title",""), threshold=0.92)
        if name:
            k = "snapshot:" + name
            r = dict(r)
            r["matched_snapshot_name"] = name
            r["snapshot_match_score"] = f"{score:.4f}"
            canonical[k] = merge_record(canonical[k], r) if k in canonical else r
        else:
            leftovers.append(r)
    return list(canonical.values()) + leftovers

def write_dedup(path, rows):
    fields = FIELDS + ["matched_snapshot_name","snapshot_match_score"]
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(sorted(rows, key=lambda r: norm(r.get("title",""))))

def main():
    # Scientific candidate pool: frozen primary venue universe plus the
    # explicit preprint supplementation route.
    candidate_records = (
        read_records(ART / "01_base_candidates.csv")
        + read_records(ART / "01_preprint_supplement_candidates.csv")
        + read_records(ART / "02_supplement_admissible.csv")
    )
    candidates = dedupe_records(candidate_records)
    write_dedup(ART / "03_candidates_dedup.csv", candidates)

    # Outside-primary records are preserved, deduplicated, and auditable, but
    # they never enter C/T/I/A/D screening because V=no already makes E false.
    context_records = (
        read_records(ART / "01_outside_primary_context.csv")
        + read_records(ART / "02_supplement_outside_primary_context.csv")
    )
    context = dedupe_records(context_records)
    write_dedup(ART / "03_contextual_outside_primary.csv", context)

    print(f"Wrote {len(candidates)} admissible-route deduplicated candidates.")
    print(f"Wrote {len(context)} outside-primary contextual records.")

if __name__ == "__main__":
    main()
