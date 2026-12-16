---
name: repo-hygiene-watch
description: "Read-first loop that keeps a GitHub repo tidy: dead branches, stale PRs, and drifted settings such as branch protection, required checks, and secret scanning. Proves each branch is safe before proposing deletion, separates abandoned PRs from ones waiting on you, and reports only what is new since the last accepted baseline. Use when asked to clean up GitHub, delete old branches, close stale PRs, lock down main, audit repo settings, or run a recurring repo check. NOT for preparing a local repo's first push, moving active PRs forward (use pr-shepherd), or dead code inside the codebase (use dead-code-reaper)."
tags:
  - collaboration
  - github
  - loop
---

# Repo Hygiene Watch

Tidying a shared repo means deleting things other people made. The scan is cheap
and safe; the cleanup is neither. So scan freely, prove each item, and change
only what was proven or approved.

**Output:** a findings list showing what is safe, what needs a person, and what
to keep. When cleanup is approved, also a log that can undo every change.

## When NOT to Use

- Moving active PRs forward: [pr-shepherd](../pr-shepherd/SKILL.md).
- Opening a change: [team-change-flow](../team-change-flow/SKILL.md).
- Unused code inside the codebase: the `dead-code-reaper` skill, if installed.

## 1. Branches

```bash
python <this-skill>/scripts/branch-audit.py          # run inside the repo; read-only
```

It fetches, then sorts every remote branch. Without Python, apply the same rules
by hand, first match wins:

| Verdict | Rule |
|---|---|
| `keep` | Default or protected branch; head of an open PR; base of any PR; or named in a workflow or doc |
| `safe` | Merged once, by a PR into the default branch, with no commits added since |
| `ask` | Everything else: commits pushed after the merge, a PR closed or merged elsewhere, no PR, or a branch level with the default that may be a deploy target |

`git branch --merged` is not enough in either direction. It misses squash-merged
branches, and it lists live release branches as merged.

"Delete the dead branches" covers `safe`. Every `ask` branch needs a yes from
whoever wrote its commits, and the report names that person. A tip commit's
author is not enough, so use the script's full author list. Commits pushed after
a merge are often a fix that never shipped, so say what they contain.

## 2. Stale PRs

Age does not make a PR stale. Find whose move it is.

| Last word | Meaning | Action |
|---|---|---|
| The author, asking for review | **We** are late | Review it or name a reviewer. Never close it as inactive |
| Us, requesting changes, 30+ days ago | Author is quiet | Draft a friendly check-in; propose closing if it stays quiet |
| Replaced by a merged PR | Superseded | Propose closing, with a link to the replacement |

"Close the stale PRs" covers only the PRs the table proposes to close. If the
user still wants a PR closed that is waiting on us, the comment must say the
delay was ours.

## 3. Settings

Read and save the current state before any change:

```bash
gh api repos/{owner}/{repo}                             # merge options, security_and_analysis
gh api repos/{owner}/{repo}/rulesets
gh api repos/{owner}/{repo}/branches/<default>/protection   # 404 = none
gh api --paginate repos/{owner}/{repo}/collaborators --jq '.[] | select(.permissions.push) | .login'
```

Baseline for a team repo: PR required for the default branch, force-push and
deletion blocked, at least one required check, merged branches deleted
automatically, secret scanning and push protection on where the plan has them.

Before locking down the default branch:

- **Use one mechanism.** Extend what exists; otherwise create a ruleset. Never
  set up a ruleset and branch protection together, because both apply and the
  next person will find only one.
- **Require only checks that run on every PR.** A check from a workflow with
  `paths:` or `branches:` filters may never start, and the PR then waits forever.
  Take the name from a recent run, not from the YAML.
- **Count the approvers.** If only one person can approve, a required approval
  blocks that person's own PRs. Ask before turning it on.
- **Read it back.** If the read-back does not show the change, report it as not
  applied. Do not try the other mechanism to make it stick.

## 4. Cleanup

Show the plan first: the `safe` deletions, the proposed closes with comment text,
and the settings changes. If the user already asked for the cleanup, carry out
the `safe` deletions and hold the rest for a yes.

Record the undo before each change. These lines go in the message to the user,
however short they asked it to be; "see the log" is not enough:

```
deleted  <branch>  <sha>  undo: git push origin <sha>:refs/heads/<branch>
setting  <name>    <old> -> <new>   undo: <command>
```

Delete with a check that nobody pushed in the meantime:
`git push --force-with-lease=<branch>:<sha> origin :refs/heads/<branch>`

## As a recurring loop

Detection only. Each cycle runs sections 1 to 3 without changing anything,
compares the result with `agent-state/REPO_HYGIENE_BASELINE.json`, and files only
new findings to `agent-state/REPO_HYGIENE.md`. If the repo does not track
`agent-state/`, keep both files outside the checkout. The baseline holds the findings the
user has accepted, and only the user advances it. Cleanup is always a separate,
approved run. Stop after one scan; if nothing is new, say so in one line. Run one
cycle by hand, then offer a weekly schedule and wait for a yes.
