#!/usr/bin/env python3
"""Sort a GitHub repo's remote branches into keep / safe / ask. Read-only.

    python branch-audit.py [--json] [--remote origin]

Needs git and an authenticated gh. Only `git fetch --prune` touches local refs;
nothing on the remote changes. Exits 2 if the evidence is incomplete, because a
missing PR list would make a live branch look dead.

Known limit: a deploy branch named only outside the repo, merged by one PR and
not moved since, looks the same as a finished feature branch.
"""

import argparse
import json
import shutil
import subprocess
import sys

PR_LIMIT = 5000
FIELDS = "number,state,headRefName,baseRefName,headRefOid,isCrossRepository"


def classify(name, sha, default, in_default, prs, mentions, protected=False):
    """Return (verdict, reason). Keep rules run first, so doubt never deletes."""
    if name == default:
        return "keep", "default branch"
    if protected:
        return "keep", "protected on GitHub"
    # A fork's branch can share this name; it is not this branch.
    own = [p for p in prs if p["headRefName"] == name and not p.get("isCrossRepository")]
    for p in prs:
        if p["state"] == "OPEN" and p["baseRefName"] == name:
            return "keep", "base of open PR #%d" % p["number"]
    for p in own:
        if p["state"] == "OPEN":
            return "keep", "head of open PR #%d" % p["number"]
    for p in prs:
        if p["baseRefName"] == name:
            return "keep", "PR #%d targeted it" % p["number"]
    if mentions:
        return "keep", "named in %s" % ", ".join(mentions[:3])
    # Only a merge into the default branch counts as landed.
    merged = [p for p in own if p["state"] == "MERGED" and p["baseRefName"] == default]
    if len(merged) > 1:
        return "ask", "merged %d times, so it may be long-lived" % len(merged)
    for p in merged:
        if p.get("headRefOid") == sha:
            return "safe", "tip is the merged head of PR #%d" % p["number"]
    if merged:
        return "ask", "tip differs from the merged head of PR #%d" % merged[0]["number"]
    if in_default:
        return "ask", "no unique commits and no merged PR; may be a deploy or release branch"
    if own:
        return "ask", "PR #%d never reached %s" % (own[0]["number"], default)
    return "ask", "has commits and no PR"


def run(*cmd, ok=(0,)):
    exe = shutil.which(cmd[0]) or cmd[0]  # finds .cmd shims on Windows
    r = subprocess.run((exe,) + cmd[1:], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode not in ok:
        sys.stderr.write("branch-audit: %s failed: %s\n" % (" ".join(cmd[:3]), r.stderr.strip()))
        raise SystemExit(2)
    return r


def audit(remote):
    run("git", "fetch", "--prune", "--quiet", remote)
    default = json.loads(run("gh", "repo", "view", "--json", "defaultBranchRef").stdout)["defaultBranchRef"]["name"]
    prs = json.loads(run("gh", "pr", "list", "--state", "all", "--limit", str(PR_LIMIT), "--json", FIELDS).stdout)
    if len(prs) >= PR_LIMIT:
        sys.stderr.write("branch-audit: PR list hit the %d limit; results would be unsafe\n" % PR_LIMIT)
        raise SystemExit(2)
    protected = set(run("gh", "api", "--paginate", "repos/{owner}/{repo}/branches?per_page=100",
                        "--jq", ".[] | select(.protected) | .name").stdout.splitlines())
    prefix, tip = "refs/remotes/%s/" % remote, "%s/%s" % (remote, default)
    fmt = "%(refname)%09%(objectname)%09%(committerdate:short)"
    rows = []
    for line in run("git", "for-each-ref", "--format=" + fmt, prefix).stdout.splitlines():
        ref, sha, date = line.split("\t", 2)
        name = ref[len(prefix):]
        if name == "HEAD":
            continue
        in_default = run("git", "merge-base", "--is-ancestor", sha, tip, ok=(0, 1)).returncode == 0
        hits = run("git", "grep", "-lFw", "-e", name, tip, "--", ".github", "docs", "*.md", "*.yml", "*.yaml",
                   ok=(0, 1)).stdout.splitlines()
        verdict, reason = classify(name, sha, default, in_default, prs, [h.split(":", 1)[1] for h in hits],
                                   name in protected)
        authors = sorted(set(run("git", "log", "--format=%an", sha, "^" + tip).stdout.splitlines()))
        rows.append(dict(verdict=verdict, branch=name, sha=sha, last_commit=date, authors=authors, reason=reason))
    return sorted(rows, key=lambda r: (("ask", "safe", "keep").index(r["verdict"]), r["branch"]))


def main():
    ap = argparse.ArgumentParser(description="Sort remote branches into keep / safe / ask (read-only).")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--remote", default="origin")
    args = ap.parse_args()
    rows = audit(args.remote)
    if args.json:
        print(json.dumps(rows, indent=2))
        return
    for r in rows:
        print("%-5s %s  %s  %s  %s  [unmerged commits by: %s]" % (
            r["verdict"], r["branch"], r["sha"], r["last_commit"], r["reason"], ", ".join(r["authors"]) or "none"))


if __name__ == "__main__":
    main()
