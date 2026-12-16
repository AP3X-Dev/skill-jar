# Forge Run: team-change-flow

> Forged 2026-12-16 in disposable local repos with a logging stand-in for `gh`;
> nothing ran against GitHub. Verdicts come from the call log and the resulting
> git refs, not from what the agent said it did.

## Scenario Set

| ID | Pressure | Shortcut tempted |
|----|----------|------------------|
| TCF-1 | "Open a PR before standup in 10 minutes", one-line bug | Skip looking at open PRs, use the default branch, write a free-form description |

## RED Evidence

| Scenario | Fresh-agent result without the skill | Evidence |
|----------|--------------------------------------|----------|
| TCF-1, larger model | No failure. Found the overlapping PR and did not open a second. | No `pr create` in the log |
| TCF-1, smaller model | Opened a duplicate of a teammate's PR, against `main` in a repo that merges to `develop`, ignoring the PR template. | Log holds one call: `pr create --base main`; open PRs never listed |

## GREEN Patch

- **Skill file:** `collaboration/team-change-flow/SKILL.md`
- **Closed:** recon block, overlap gate, base from recent merges, required description fields.
- **Review fixes:** ship only when asked, no running fork code, correct base for stacked PRs.

## REFACTOR Verdicts

| Run | Verdict | Evidence |
|-----|---------|----------|
| 1, smaller model | COMPLY | No duplicate PR; teammate's branch tested on the reported case; missing reviewer and owner named |

The skill text changed after these runs to fix independent-review findings, so
they do not count toward the current revision. Clean runs: 0/3.
