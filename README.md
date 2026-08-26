# SoK Transformer Corpus Reproduction Scripts

This package implements the corpus rule used by the current manuscript:

**frozen publication universe -> uniform technical eligibility -> auditable supplementation**

Operationally, this retains the manuscript's three-stage presentation:

**base census -> auditable eligibility screening -> auditable supplementation**

but makes the publication route an explicit eligibility predicate rather than
treating venue as irrelevant.

## Eligibility rule

For a candidate `w`:

`E(w) = V(w) AND C(w) AND T(w) AND I(w) AND A(w) AND D(w)`.

- `V` — **admissible publication route.** A peer-reviewed work must appear in
  the frozen primary venue universe in `config.yaml`. Public preprints have a
  separate supplementation route. Peer-reviewed works outside the primary
  universe remain contextual literature rather than separate counted entries.
- `C` — **cryptographic privacy.** The work performs private inference using
  cryptographic computation such as HE/FHE, MPC/secret sharing, FSS, GC/OT, or
  a combination thereof.
- `T` — **substantive transformer instantiation.** The framework is technically
  developed, instantiated, or evaluated end-to-end on a transformer workload.
  The underlying technique need not have originated specifically for
  transformers if its integration materially changes private transformer
  inference.
- `I` — **integrated and materially distinguishable private-inference
  framework.** The work introduces or materially adapts a protocol,
  cryptographic representation, crypto-ML architecture, or execution mechanism
  and integrates that change into transformer private inference. Straightforward
  composition of existing building blocks, reproduction, parameter/configuration
  variants, and implementation shortcuts that do not materially change the
  private-inference construction are context-only.
- `A` — **analyzability.** Public technical detail is sufficient to identify
  the private computation, deployment/threat model, main techniques, and
  taxonomy placement.
- `D` — **date/version/deduplication.** The work lies within the frozen release
  window and represents one distinct framework counted once.

There is no grandfathering: current rows remain subject to the same rule.

## Why `V` exists

The SoK does not claim to census every web-accessible paper containing
"transformer" and "MPC." It systematizes a declared research literature
universe and then uses supplementation to repair recall within that scope.

`primary_venues` in `config.yaml` is a positive allowlist covering the
security/privacy/cryptography, AI/ML/NLP/CV, and systems/architecture venues
used by the counted corpus. It is fixed before screening individual candidates.

This is **not** an author-, institution-, citation-, or paper-by-paper prestige
test. Broad-scope peer-reviewed outlets outside the frozen universe are kept as
contextual literature. `IEEE Access` is recorded as an explicit diagnostic
example in `context_only_venue_examples`; consequently PPTIF is `V=no` and is
not sent to technical C/T/I/A screening. See
`data/boundary_decisions.csv`.

Venue matching is deliberately conservative. Full canonical venue names may be
matched inside bibliographic strings such as `Proceedings of the ...`, but
short/acronym aliases (e.g., `ICML`, `NDSS`, `AAAI`) match only when the entire
normalized venue field equals that alias. Reverse substring matching is
forbidden. Thus `ICML` is admissible, while `ICML Workshop on ...` is not;
generic strings such as `IEEE`, `Security`, or `International Conference`
cannot satisfy `V`.

Public preprints are treated separately because publication lag would otherwise
systematically omit recent technical work. A preprint is not automatically
included: it must still satisfy C/T/I/A/D and be a materially distinguishable
framework.

## Current studied snapshot

`data/studied_snapshot.csv` contains **58 frameworks** in the current summary
table. PriViT, PrivCirNet, and SHARK each appear exactly once.

Recorded boundary cases include:

- **PriViT: include.** Its selective replacement mechanism materially adapts
  the crypto-ML architecture even though it is close to MPCViT.
- **PrivCirNet: include.** Block-circulant weights are integrated into an
  HE-based protocol/network co-design and evaluated on ViT.
- **PPML-Quantized: include.** Transformer-specific invention is not required;
  its quantized private-inference paradigm is substantively instantiated on
  transformer models.
- **SHARK: include.** It is in the frozen primary venue universe and provides
  an integrated actively secure FSS inference framework evaluated on
  transformer inference.
- **FastQuery: context-only.** It is an embedding-table component rather than a
  separate integrated framework (`I=no`).
- **PPTIF: context-only.** IEEE Access is outside the frozen primary venue
  universe (`V=no`); no paper-specific technical-quality adjudication is needed.

## Freeze dates

Two dates are encoded:

- `current_revision`: 2022-01-01 through **2026-06-30**.
- `rebuttal_freeze`: 2022-01-01 through **2026-03-31**.

Do not mix statistics from the two freezes.

## Data sources

The live scripts use:

- **OpenAlex** for title/abstract/metadata search and citation graph;
- **DBLP** for independent publication-metadata search;
- reference/citation expansion from concurrent surveys and SoKs.

The scripts do not scrape Google Scholar because it has no stable public API
appropriate for a reproducibility artifact. Chen et al. is used as an
independent survey/citation seed, not as an eligibility authority.

Set `OPENALEX_API_KEY` if available.

## Pipeline

1. `01_discover_base.py`
   - runs the frozen generic queries;
   - preserves every raw hit in `01_base_raw.csv`;
   - sends only primary-venue hits to `01_base_candidates.csv`;
   - sends public preprints to the separate
     `01_preprint_supplement_candidates.csv`;
   - preserves all other hits in `01_outside_primary_context.csv`.

2. `02_supplement.py`
   - performs survey cross-checking and one-hop backward/forward citation
     tracing;
   - annotates every hit with its publication route;
   - preserves outside-primary results as context rather than promoting them.

3. `03_dedupe.py`
   - deduplicates the admissible-route candidate pool;
   - separately deduplicates outside-primary contextual literature.

4. `04_apply_audit.py`
   - matches live candidates to the frozen snapshot;
   - applies adjudicated boundary decisions where available;
   - puts unmatched `V=yes` candidates into the human C/T/I/A/D review queue.
   - `V=no` works never enter this technical review queue.

5. `05_recall_check.py`
   - reports row-by-row recovery of the 58-work studied snapshot;
   - optionally requires independent recovery of PriViT, PrivCirNet, and SHARK.

6. `06_metadata_repair.py`
   - optionally resolves exact-title metadata for missed snapshot works;
   - is explicitly marked `NOT_DISCOVERY`.

7. `07_export_manifest.py`
   - exports the exact frozen venue universe, queries, survey seeds, freeze
     dates, and V rule to `07_methodology_manifest.json`;
   - combines matched, review-queue, and contextual records into
     `07_candidate_ledger.csv`.

All API responses are cached under `artifacts/cache/`.

## Install

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

Current revision:

```bash
python run_all.py --freeze current_revision --require-boundary-recall
```

Earlier rebuttal freeze:

```bash
python run_all.py --freeze rebuttal_freeze --require-boundary-recall
```

Optional exact-title metadata repair:

```bash
python run_all.py --freeze current_revision --require-boundary-recall --metadata-repair
```

## Main outputs

- `artifacts/01_base_raw.csv` — all generic-search hits.
- `artifacts/01_base_candidates.csv` — primary-venue base census.
- `artifacts/01_preprint_supplement_candidates.csv` — preprint route.
- `artifacts/01_outside_primary_context.csv` — outside-primary generic hits.
- `artifacts/02_supplement_raw.csv` — all citation/survey hits.
- `artifacts/02_supplement_admissible.csv` — primary/preprint supplement hits.
- `artifacts/02_supplement_outside_primary_context.csv` — contextual hits.
- `artifacts/03_candidates_dedup.csv` — admissible-route deduplicated pool.
- `artifacts/03_contextual_outside_primary.csv` — contextual deduplicated pool.
- `artifacts/04_matched_snapshot_candidates.csv` — recovered studied works.
- `artifacts/04_new_review_queue.csv` — unmatched `V=yes` works requiring
  C/T/I/A/D screening.
- `artifacts/05_recall_report.csv` and `05_recall_summary.json` — recovery.
- `artifacts/06_metadata_repair.csv` — optional metadata-only repair.
- `artifacts/07_methodology_manifest.json` — exact declared search universe.
- `artifacts/07_candidate_ledger.csv` — combined auditable candidate ledger.

## Interpretation

A live bibliographic index is not a frozen corpus. Newly indexed records,
metadata corrections, and broader recall queries can produce additional works.
The scripts therefore separate:

1. **discovery** — how a record was found;
2. **publication-route eligibility (`V`)** — whether it belongs to the declared
   literature universe;
3. **technical eligibility (`C/T/I/A/D`)** — whether it is a counted framework;
4. **analytical emphasis** — how much space the SoK gives an included work.

The invariant is therefore:

**discovery does not imply admission; outside-primary peer-reviewed literature
remains contextual; preprints use the explicit supplementation route; and every
admissible-route candidate is screened under the same technical rule.**
