#!/usr/bin/env python3
import argparse, json
from common import *

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--freeze", default=None)
    args = ap.parse_args()

    cfg = load_config()
    freeze_name = args.freeze or cfg["default_freeze"]
    freeze = cfg["freezes"][freeze_name]
    start, cutoff = freeze["start"], freeze["cutoff"]

    records = []
    seed_manifest = []

    # (A) Concurrent-survey cross-checking: import their reference neighborhoods.
    for seed_title in cfg["survey_seeds"]:
        seed = openalex_resolve_title(seed_title, cfg)
        if not seed:
            seed_manifest.append({"seed": seed_title, "resolved": False})
            continue
        seed_manifest.append({
            "seed": seed_title,
            "resolved": True,
            "resolved_title": seed.get("title"),
            "openalex_id": seed.get("id"),
            "similarity": title_similarity(seed_title, seed.get("title") or ""),
        })
        refs = (seed.get("referenced_works") or [])[: cfg["network"]["max_backward_refs_per_seed"]]
        for ref_id in refs:
            try:
                w = openalex_get(ref_id, cfg)
            except Exception:
                continue
            r = annotate_route(openalex_record(w, f"survey_reference:{seed_title}"), cfg)
            if r["publication_date"] and not (start <= r["publication_date"] <= cutoff):
                continue
            if lexical_relevant(r["title"], r["abstract"], cfg):
                records.append(r)

    # (B) One-hop backward/forward citation tracing from high-recall base hits.
    base = read_records(ART / "01_base_candidates.csv")
    traced = 0
    seen_openalex = set()
    for b in base:
        if traced >= cfg["network"]["max_trace_seeds"]:
            break
        if b["source_api"] != "openalex" or not b["record_id"]:
            continue
        if b["record_id"] in seen_openalex:
            continue
        if not lexical_relevant(b["title"], b["abstract"], cfg):
            continue
        seen_openalex.add(b["record_id"])
        traced += 1
        try:
            seed = openalex_get(b["record_id"], cfg)
        except Exception:
            continue

        # Backward references
        for ref_id in (seed.get("referenced_works") or [])[:cfg["network"]["max_backward_refs_per_seed"]]:
            try:
                w = openalex_get(ref_id, cfg)
            except Exception:
                continue
            r = annotate_route(openalex_record(w, f"backward_citation:{b['title']}"), cfg)
            if r["publication_date"] and not (start <= r["publication_date"] <= cutoff):
                continue
            if lexical_relevant(r["title"], r["abstract"], cfg):
                records.append(r)

        # Forward citations
        try:
            citers = iter_openalex_citers(b["record_id"], start, cutoff, cfg)
            for w in citers:
                r = openalex_record(w, f"forward_citation:{b['title']}")
                if lexical_relevant(r["title"], r["abstract"], cfg):
                    records.append(r)
        except Exception:
            pass

    out = ART / "02_supplement_raw.csv"
    write_records(out, records)
    admissible = [r for r in records if r.get("R") == "yes"]
    context = [r for r in records if r.get("R") == "no"]
    write_records(ART / "02_supplement_admissible.csv", admissible)
    write_records(ART / "02_supplement_outside_primary_context.csv", context)
    (ART / "02_supplement_manifest.json").write_text(
        json.dumps({
            "freeze": freeze_name,
            "start": start,
            "cutoff": cutoff,
            "survey_seeds": seed_manifest,
            "trace_seed_count": traced,
            "records": len(records),
            "admissible_route_records": len(admissible),
            "outside_primary_context_records": len(context),
            "generated_at": now_iso(),
        }, indent=2),
        encoding="utf-8",
    )
    print(f"Wrote {len(records)} supplementary raw records to {out}")
    print(f"Admissible-route supplementary records: {len(admissible)}")
    print(f"Outside-primary contextual supplementary records: {len(context)}")

if __name__ == "__main__":
    main()
