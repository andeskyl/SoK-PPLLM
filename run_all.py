#!/usr/bin/env python3
import argparse, subprocess, sys

def run(cmd):
    print("+", " ".join(cmd), flush=True)
    subprocess.run(cmd, check=True)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--freeze", choices=["current_revision","rebuttal_freeze"], default="current_revision")
    ap.add_argument("--require-boundary-recall", action="store_true")
    ap.add_argument("--metadata-repair", action="store_true")
    args = ap.parse_args()

    py = sys.executable
    run([py, "01_discover_base.py", "--freeze", args.freeze])
    run([py, "02_supplement.py", "--freeze", args.freeze])
    run([py, "03_dedupe.py"])
    run([py, "04_apply_audit.py"])
    cmd = [py, "05_recall_check.py"]
    if args.require_boundary_recall:
        cmd.append("--require-boundary-recall")
    run(cmd)
    if args.metadata_repair:
        run([py, "06_metadata_repair.py"])
    run([py, "07_export_manifest.py"])

if __name__ == "__main__":
    main()
