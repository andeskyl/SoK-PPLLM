from __future__ import annotations

import csv
import hashlib
import json
import os
import re
import time
import unicodedata
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from difflib import SequenceMatcher
from pathlib import Path
from typing import Iterable, Iterator, Optional
from urllib.parse import quote

import requests
import yaml

ROOT = Path(__file__).resolve().parent
ART = ROOT / "artifacts"
CACHE = ART / "cache"
ART.mkdir(exist_ok=True)
CACHE.mkdir(exist_ok=True)

def load_config():
    with (ROOT / "config.yaml").open(encoding="utf-8") as f:
        return yaml.safe_load(f)

def now_iso():
    return datetime.now(timezone.utc).isoformat()

def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s or "")
    s = s.encode("ascii", "ignore").decode("ascii")
    s = s.lower().replace("–", "-").replace("—", "-")
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()

def title_similarity(a: str, b: str) -> float:
    return SequenceMatcher(None, norm(a), norm(b)).ratio()

def reconstruct_abstract(inv):
    if not inv:
        return ""
    positions = []
    for word, idxs in inv.items():
        for i in idxs:
            positions.append((i, word))
    positions.sort()
    return " ".join(w for _, w in positions)

def venue_of_openalex(w):
    loc = w.get("primary_location") or {}
    return loc.get("raw_source_name") or ""
    #src = loc.get("source") or {}
    #return src.get("display_name") or ""

def ids_of_openalex(w):
    ids = w.get("ids") or {}
    doi = ids.get("doi") or w.get("doi") or ""
    doi = doi.replace("https://doi.org/", "").lower()
    arxiv = ""
    for loc in w.get("locations") or []:
        landing = (loc or {}).get("landing_page_url") or ""
        m = re.search(r"arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})", landing, re.I)
        if m:
            arxiv = m.group(1)
            break
    return doi, arxiv

def _short_venue_alias(alias: str) -> bool:
    """Return True for acronym/abbreviated aliases that must match exactly."""
    raw = (alias or "").strip()
    normalized = norm(raw)
    if not normalized:
        return False
    # Acronyms/abbreviations are intentionally exact-only: allowing substring
    # matches would admit, e.g., "ICML Workshop ..." through the alias "ICML".
    return len(normalized.split()) == 1 or len(normalized) <= 12

def primary_venue(venue: str, cfg) -> bool:
    """Test membership in the frozen primary publication universe.

    Full venue names may occur inside bibliographic strings such as
    "Proceedings of the ...", so they use one-way containment
    (allowlisted-name IN observed-venue). Short/acronym aliases are accepted
    only when the complete normalized venue field equals the alias.

    We deliberately do NOT use reverse containment (observed IN allowlisted):
    that would make generic strings such as "IEEE", "Security", or
    "International Conference" spuriously admissible.
    """
    nv = norm(venue)
    if not nv:
        return False
    for group in cfg["primary_venues"].values():
        for alias in group:
            na = norm(alias)
            if not na:
                continue
            if _short_venue_alias(alias):
                if nv == na:
                    return True
            elif na in nv:
                return True
    return False

def context_only_venue_example(venue: str, cfg) -> bool:
    nv = norm(venue)
    if not nv:
        return False
    for alias in cfg.get("context_only_venue_examples", []):
        na = norm(alias)
        if na and (na in nv or nv in na):
            return True
    return False

def is_preprint_record(r) -> bool:
    if (r.get("arxiv_id") or "").strip():
        return True
    v = norm(r.get("venue", ""))
    u = (r.get("url") or "").lower()
    rid = (r.get("record_id") or "").lower()
    return (
        v in {"arxiv", "corr", "preprint"}
        or "arxiv.org" in u
        or "journals/corr/" in rid
    )

def publication_route(r, cfg) -> str:
    """Return the V-route classification used by corpus screening."""
    if primary_venue(r.get("venue", ""), cfg):
        return "primary_peer_reviewed"
    if is_preprint_record(r):
        return "preprint_supplement"
    if context_only_venue_example(r.get("venue", ""), cfg):
        return "outside_primary_context"
    return "outside_primary_or_unknown"

def r_eligible(r, cfg) -> bool:
    return publication_route(r, cfg) in {"primary_peer_reviewed", "preprint_supplement"}

def annotate_route(r, cfg):
    out = dict(r)
    out["primary_venue"] = "yes" if primary_venue(out.get("venue", ""), cfg) else "no"
    out["publication_route"] = publication_route(out, cfg)
    out["R"] = "yes" if r_eligible(out, cfg) else "no"
    return out

def lexical_relevant(title: str, abstract: str, cfg) -> bool:
    text = norm((title or "") + " " + (abstract or ""))
    t = any(norm(x) in text for x in cfg["prefilter"]["transformer_terms"])
    p = any(norm(x) in text for x in cfg["prefilter"]["privacy_crypto_terms"])
    return t and p

def cached_get(url, params=None, timeout=30, sleep=0.0):
    params = params or {}
    key = hashlib.sha256((url + "\n" + json.dumps(params, sort_keys=True)).encode()).hexdigest()
    p = CACHE / f"{key}.json"
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    headers = {"User-Agent": "SoK-Transformer-Corpus-Repro/1.0"}
    r = requests.get(url, params=params, timeout=timeout, headers=headers)
    r.raise_for_status()
    data = r.json()
    p.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    if sleep:
        time.sleep(sleep)
    return data

def openalex_params(cfg):
    p = {}
    key = None
    # TODO: Uncomment the code below to use your OpenAlex API key
    # key = cfg["OPENALEX_API_KEY"]
    if key:
        p["api_key"] = key
    return p

def iter_openalex_search(query, start, cutoff, cfg):
    net = cfg["network"]
    cursor = "*"
    while cursor:
        params = {
            "search.title_and_abstract": query,
            "filter": f"from_publication_date:{start},to_publication_date:{cutoff}",
            "per_page": net["openalex_per_page"],
            "cursor": cursor,
            **openalex_params(cfg),
        }
        data = cached_get(
            "https://api.openalex.org/works",
            params=params,
            timeout=net["timeout_seconds"],
            sleep=net["sleep_seconds"],
        )
        for w in data.get("results", []):
            yield w
        cursor = (data.get("meta") or {}).get("next_cursor")
        if not data.get("results"):
            break

def openalex_resolve_title(title, cfg):
    params = {"search.title": title, "per_page": 10, **openalex_params(cfg)}
    data = cached_get(
        "https://api.openalex.org/works",
        params=params,
        timeout=cfg["network"]["timeout_seconds"],
        sleep=cfg["network"]["sleep_seconds"],
    )
    cand = data.get("results", [])
    if not cand:
        return None
    return max(cand, key=lambda w: title_similarity(title, w.get("title") or ""))

def openalex_get(work_id, cfg):
    wid = work_id.rsplit("/", 1)[-1]
    return cached_get(
        f"https://api.openalex.org/works/{wid}",
        params=openalex_params(cfg),
        timeout=cfg["network"]["timeout_seconds"],
        sleep=cfg["network"]["sleep_seconds"],
    )

def iter_openalex_citers(work_id, start, cutoff, cfg):
    wid = work_id.rsplit("/", 1)[-1]
    cursor = "*"
    net = cfg["network"]
    seen = 0
    maxn = net["max_forward_citations_per_seed"]
    while cursor and seen < maxn:
        params = {
            "filter": f"cites:{wid},from_publication_date:{start},to_publication_date:{cutoff}",
            "per_page": min(net["openalex_per_page"], maxn-seen),
            "cursor": cursor,
            **openalex_params(cfg),
        }
        data = cached_get(
            "https://api.openalex.org/works",
            params=params,
            timeout=net["timeout_seconds"],
            sleep=net["sleep_seconds"],
        )
        results = data.get("results", [])
        if not results:
            break
        for w in results:
            yield w
            seen += 1
            if seen >= maxn:
                break
        cursor = (data.get("meta") or {}).get("next_cursor")

def iter_dblp_search(query, start_year, end_year, cfg):
    net = cfg["network"]
    params = {
        "q": query,
        "format": "json",
        "h": net["dblp_hits"],
        "c": 0,
    }
    data = cached_get(
        "https://dblp.org/search/publ/api",
        params=params,
        timeout=net["timeout_seconds"],
        sleep=net["sleep_seconds"],
    )
    hits = (((data.get("result") or {}).get("hits") or {}).get("hit") or [])
    for h in hits:
        info = h.get("info") or {}
        try:
            y = int(info.get("year"))
        except Exception:
            continue
        if start_year <= y <= end_year:
            yield info

def openalex_record(w, provenance):
    doi, arxiv = ids_of_openalex(w)
    return {
        "record_id": w.get("id") or "",
        "source_api": "openalex",
        "title": w.get("title") or "",
        "year": w.get("publication_year") or "",
        "publication_date": w.get("publication_date") or "",
        "venue": venue_of_openalex(w),
        "doi": doi,
        "arxiv_id": arxiv,
        "abstract": reconstruct_abstract(w.get("abstract_inverted_index")),
        "url": ((w.get("primary_location") or {}).get("landing_page_url") or w.get("id") or ""),
        "provenance": provenance,
    }

def dblp_record(info, provenance):
    authors = info.get("authors") or {}
    return {
        "record_id": info.get("key") or info.get("url") or "",
        "source_api": "dblp",
        "title": info.get("title") or "",
        "year": info.get("year") or "",
        "publication_date": "",
        "venue": info.get("venue") or "",
        "doi": (info.get("doi") or "").lower(),
        "arxiv_id": "",
        "abstract": "",
        "url": info.get("ee") if isinstance(info.get("ee"), str) else info.get("url") or "",
        "provenance": provenance,
    }

FIELDS = [
    "record_id","source_api","title","year","publication_date","venue",
    "doi","arxiv_id","abstract","url","provenance","primary_venue",
    "publication_route","R"
]

def write_records(path: Path, records):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        w.writeheader()
        for r in records:
            w.writerow(r)

def read_records(path: Path):
    if not path.exists():
        return []
    with path.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))

def candidate_key(r):
    if r.get("doi"):
        return "doi:" + r["doi"].lower()
    if r.get("arxiv_id"):
        return "arxiv:" + r["arxiv_id"].lower()
    return "title:" + norm(r.get("title",""))

def merge_record(a, b):
    out = dict(a)
    for k, v in b.items():
        if k == "provenance":
            vals = {x for x in (out.get(k,"") + ";" + (v or "")).split(";") if x}
            out[k] = ";".join(sorted(vals))
        elif not out.get(k) and v:
            out[k] = v
    return out

def load_snapshot():
    with (ROOT / "data" / "studied_snapshot.csv").open(encoding="utf-8") as f:
        return list(csv.DictReader(f))

def load_aliases():
    out = {}
    with (ROOT / "data" / "title_aliases.csv").open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            out.setdefault(r["canonical_name"], []).append(r["title_alias"])
    for r in load_snapshot():
        out.setdefault(r["canonical_name"], []).append(r["canonical_title"])
    return out

def match_snapshot_title(title, threshold=0.92):
    aliases = load_aliases()
    best = (0.0, None)
    for name, vals in aliases.items():
        for v in vals:
            s = title_similarity(title, v)
            if s > best[0]:
                best = (s, name)
    return best[1] if best[0] >= threshold else None, best[0]
