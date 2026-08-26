Corpus reproduction revision

- Added V to the eligibility predicate: E = V ∧ C ∧ T ∧ I ∧ A ∧ D.
- Converted primary_venues from a discovery-only list into the frozen
  peer-reviewed publication universe.
- Added journal/workshop aliases needed by current counted frameworks.
- Added IEEE Access as an explicit context-only diagnostic example.
- Split generic discovery into primary-venue base, preprint supplement, and
  outside-primary contextual outputs.
- Prevented outside-primary works from entering the technical review queue.
- Strengthened I to require a materially distinguishable integrated framework.
- Added PPTIF as V=no/context-only; no technical-quality adjudication required.
- Added SHARK to the frozen snapshot, bringing it from 57 to 58 works.
- Added SHARK to boundary-recall tests.
- Added methodology-manifest and combined candidate-ledger export.
- Updated tests and README to match the manuscript's revised methodology.

Matcher hardening
-----------------
- Replaced symmetric substring venue matching with conservative one-way
  matching.
- Full canonical venue names may occur within bibliographic strings.
- Short/acronym aliases are exact-match only.
- Added adversarial regression tests rejecting workshop names and generic
  metadata strings that were previously false positives.
- Preserved the 52 peer-reviewed current rows' venue coverage.
