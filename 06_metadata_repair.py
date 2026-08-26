#!/usr/bin/env python3
import csv
from common import *

def main():
    """
    Resolve metadata for any studied-snapshot work missed by live discovery.

    IMPORTANT: this is metadata repair only. Exact-title lookup MUST NOT be
    counted as evidence that the discovery strategy found the work.
    """
    report_path = ART / "05_recall_report.csv"
    with report_path.open(encoding="utf-8") as f:
        report = list(csv.DictReader(f))
    snapshot = {r["canonical_name"]: r for r in load_snapshot()}

    repaired = []
    for r in report:
        if r["recovered_live"] == "yes":
            continue
        s = snapshot[r["canonical_name"]]
        w = openalex_resolve_title(s["canonical_title"], load_config())
        if not w:
            continue
        rr = annotate_route(openalex_record(w, "metadata_repair_exact_title_NOT_DISCOVERY"), load_config())
        rr["canonical_name"] = s["canonical_name"]
        repaired.append(rr)

    fields = FIELDS + ["canonical_name"]
    out = ART / "06_metadata_repair.csv"
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(repaired)
    print(f"Metadata-repaired {len(repaired)} missed snapshot records.")
    print("These records do NOT count toward discovery recall.")

if __name__ == "__main__":
    main()
