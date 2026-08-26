import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load(name):
    with (ROOT / "data" / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))

def test_snapshot_invariants():
    rows = load("studied_snapshot.csv")
    assert len(rows) == 58
    current = [r for r in rows if "current_table5" in r["snapshot_status"]]
    assert len(current) == 58
    for name in ("PrivCirNet", "PriViT", "SHARK"):
        assert sum(r["canonical_name"] == name for r in current) == 1

def test_boundary_decisions():
    rows = {r["canonical_name"]: r for r in load("boundary_decisions.csv")}
    assert rows["PriViT"]["decision"] == "include"
    assert rows["PriViT"]["I"] == "yes"
    assert rows["PrivCirNet"]["decision"] == "include"
    assert rows["PPML-Quantized"]["decision"] == "include"
    assert rows["FastQuery"]["decision"] == "context-only"
    assert rows["FastQuery"]["I"] == "no"
    assert rows["SHARK"]["decision"] == "include"
    assert rows["SHARK"]["V"] == "yes"
    assert rows["PPTIF"]["decision"] == "context-only"
    assert rows["PPTIF"]["V"] == "no"

def test_primary_venue_rule():
    import sys
    sys.path.insert(0, str(ROOT))
    from common import load_config, primary_venue, publication_route
    cfg = load_config()
    assert primary_venue("IEEE Symposium on Security and Privacy", cfg)
    assert primary_venue("Transactions on Machine Learning Research", cfg)
    assert not primary_venue("IEEE Access", cfg)
    r = {"venue":"IEEE Access","arxiv_id":"","url":"","record_id":""}
    assert publication_route(r, cfg) == "outside_primary_context"


def test_primary_venue_matcher_rejects_workshops_and_generic_strings():
    import sys
    sys.path.insert(0, str(ROOT))
    from common import load_config, primary_venue
    cfg = load_config()

    negatives = [
        "AAAI Workshop on Privacy-Preserving Machine Learning",
        "ICML Workshop on Privacy-Preserving Machine Learning",
        "NeurIPS Workshop on Privacy",
        "IEEE",
        "Security",
        "Proceedings",
        "International Conference",
        "IEEE Access",
        "IEEE Internet of Things Journal",
        "Information Sciences",
        "Neural Networks",
        "ACM Computing Surveys",
    ]
    for venue in negatives:
        assert not primary_venue(venue, cfg), venue

def test_primary_venue_matcher_accepts_full_names_and_exact_acronyms():
    import sys
    sys.path.insert(0, str(ROOT))
    from common import load_config, primary_venue
    cfg = load_config()

    positives = [
        "Proceedings of the IEEE Symposium on Security and Privacy",
        "USENIX Security Symposium",
        "Proceedings of the ACM Conference on Computer and Communications Security",
        "Network and Distributed System Security Symposium",
        "Proceedings on Privacy Enhancing Technologies",
        "Transactions on Machine Learning Research",
        "Neural Information Processing Systems",
        "International Conference on Machine Learning",
        "International Conference on Learning Representations",
        "AAAI Conference on Artificial Intelligence",
        "Annual Meeting of the Association for Computational Linguistics",
        "International Conference on Computer Vision",
        "The Web Conference",
        "Design Automation Conference",
        "International Conference on Computer-Aided Design",
        "IEEE Transactions on Services Computing",
        "IEEE Transactions on Network Science and Engineering",
        "International Conference on Network Protocols",
        "Security and Safety",
        "International Workshop on Security and Privacy Analytics",
        # Exact acronym/abbreviation fields remain accepted.
        "NDSS",
        "ICML",
        "NeurIPS",
        "AAAI",
        "DAC",
        "ICCAD",
    ]
    for venue in positives:
        assert primary_venue(venue, cfg), venue


def test_all_current_peer_reviewed_venue_families_are_allowlisted():
    import sys
    sys.path.insert(0, str(ROOT))
    from common import load_config, primary_venue
    cfg = load_config()
    venues = [
        'AAAI Conference on Artificial Intelligence',
        'ACM Conference on Computer and Communications Security',
        'Annual Meeting of the Association for Computational Linguistics',
        'Computer Supported Cooperative Work in Design',
        'Design Automation Conference',
        'IEEE Conference on Communications and Network Security',
        'IEEE European Symposium on Security and Privacy',
        'IEEE Symposium on Security and Privacy',
        'IEEE Transactions on Dependable and Secure Computing',
        'IEEE Transactions on Information Forensics and Security',
        'IEEE Transactions on Network Science and Engineering',
        'IEEE Transactions on Services Computing',
        'International Conference on Computer Vision',
        'International Conference on Computer-Aided Design',
        'International Conference on Learning Representations',
        'International Conference on Machine Learning',
        'International Conference on Network Protocols',
        'International Workshop on Security and Privacy Analytics',
        'Network and Distributed System Security Symposium',
        'Neural Information Processing Systems',
        'Proceedings on Privacy Enhancing Technologies',
        'Security and Safety',
        'The Web Conference',
        'Transactions on Machine Learning Research',
        'USENIX Security Symposium',
    ]
    for venue in venues:
        assert primary_venue(venue, cfg), venue
