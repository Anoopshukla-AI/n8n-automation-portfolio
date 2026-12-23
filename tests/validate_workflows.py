#!/usr/bin/env python3
"""Validate n8n workflow JSON exports. Stdlib only.
Usage: python3 tests/validate_workflows.py workflows/*.json payloads/*.json
Checks: valid JSON, name/nodes/connections present, unique node names+ids,
every connection target exists, no real-looking secrets, warns on legacy
function nodes, placeholder credential ids, CORS *, api_key in query."""
import json, re, sys
SECRET = re.compile(r"(sk-[A-Za-z0-9]{20,}|xox[bap]-|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16})")
def check(path):
    errs, warns = [], []
    try:
        data = json.load(open(path))
    except Exception as e:
        return [f"{path}: invalid JSON: {e}"], warns
    raw = json.dumps(data)
    if SECRET.search(raw): errs.append(f"{path}: possible real secret in file")
    if "payloads" in path: return errs, warns
    if not data.get("name"): errs.append(f"{path}: missing name")
    nodes = data.get("nodes") or []
    if not nodes: errs.append(f"{path}: no nodes")
    names = [n.get("name") for n in nodes]
    if len(names) != len(set(names)): errs.append(f"{path}: duplicate node names")
    ids = [n.get("id") for n in nodes if n.get("id")]
    if len(ids) != len(set(ids)): errs.append(f"{path}: duplicate node ids")
    for src, conns in (data.get("connections") or {}).items():
        if src not in names: errs.append(f"{path}: connection from unknown node {src!r}")
        for branch in (conns.get("main") or []):
            for c in branch or []:
                if c.get("node") not in names:
                    errs.append(f"{path}: connection to unknown node {c.get('node')!r}")
    for n in nodes:
        if n.get("type") == "n8n-nodes-base.function":
            warns.append(f"{path}: {n['name']} legacy function node -> Code node")
        for cred in (n.get("credentials") or {}).values():
            if str(cred.get("id","")).startswith("cred-"):
                warns.append(f"{path}: {n['name']} placeholder credential id")
    if '"allowedOrigins": "*"' in raw or '"allowedOrigins":"*"' in raw:
        warns.append(f"{path}: webhook CORS allowedOrigins=*")
    if "api_key" in raw and "$env" in raw:
        warns.append(f"{path}: API key passed in URL query (gets logged)")
    return errs, warns
def main(paths):
    all_e, all_w = [], []
    for p in paths:
        e, w = check(p); all_e += e; all_w += w
    for w in all_w: print("WARN", w)
    for e in all_e: print("FAIL", e)
    print(f"{len(paths)} files, {len(all_e)} errors, {len(all_w)} warnings")
    return 1 if all_e else 0
if __name__ == "__main__":
    sys.exit(main(sys.argv[1:] or ["payloads/sample_webhook_payloads.json"]))
