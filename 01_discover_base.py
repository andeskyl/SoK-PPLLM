#!/usr/bin/env python3
from pathlib import Path
import argparse, json
from common import *

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--freeze", default=None, help="current_revision or rebuttal_freeze")
    args = ap.parse_args()

    cfg = load_config()
    freeze_name = args.freeze or cfg["default_freeze"]
    freeze = cfg["freezes"][freeze_name]
    start, cutoff = freeze["start"], freeze["cutoff"]
    sy, ey = int(start[:4]), int(cutoff[:4])

    records = []
    for q in cfg["queries"]:
        for w in iter_openalex_search(q, start, cutoff, cfg):
            if w.get("relevance_score") > 3.0:
                records.append(annotate_route(openalex_record(w, f"base_query:openalex:{q}"), cfg))

        """
        # DBLP is chiefly title/metadata search; it complements OpenAlex.
        for info in iter_dblp_search(q, sy, ey, cfg):
            records.append(annotate_route(dblp_record(info, f"base_query:dblp:{q}"), cfg))
        """

    # Preserve every raw hit for auditability, but split the route immediately.
    # Only primary-venue hits form the base census. Public preprints enter the
    # separate supplementation route; all other peer-reviewed/unknown records
    # are retained as contextual discoveries rather than scientific candidates.
    raw_out = ART / "01_base_raw.csv"
    write_records(raw_out, records)

    base = [r for r in records if r["publication_route"] == "primary_peer_reviewed"]
    preprints = [r for r in records if r["publication_route"] == "preprint_supplement"]
    context = [r for r in records if r["R"] == "no"]
    write_records(ART / "01_base_candidates.csv", base)
    write_records(ART / "01_preprint_supplement_candidates.csv", preprints)
    write_records(ART / "01_outside_primary_context.csv", context)

    meta = {
        "freeze": freeze_name,
        "start": start,
        "cutoff": cutoff,
        "queries": cfg["queries"],
        "raw_records": len(records),
        "base_primary_records": len(base),
        "preprint_supplement_records": len(preprints),
        "outside_primary_context_records": len(context),
        "generated_at": now_iso(),
    }
    (ART / "01_base_manifest.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    print(f"Wrote {len(records)} raw records to {raw_out}")
    print(f"Primary-venue base candidates: {len(base)}")
    print(f"Preprint supplementation candidates: {len(preprints)}")
    print(f"Outside-primary contextual records: {len(context)}")

if __name__ == "__main__":
    main()
