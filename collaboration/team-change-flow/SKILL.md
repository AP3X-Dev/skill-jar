---
name: team-change-flow
description: "Use when starting or shipping a change in a repository other people also work in: before creating a branch, opening a PR, or answering 'fix this and put it up for review', 'ship this', or 'open a PR'. Finds teammates' overlapping work, the base branch the team really merges into, the PR template, and the code owners before any code is pushed. NOT for getting already-open PRs unstuck (use pr-shepherd), cleaning up branches or repo settings (use repo-hygiene-watch), or reviewing a diff (use review-panel)."
tags:
  - collaboration
  - github
  - pull-request
---

# Team Change Flow

In a shared repo the costly mistake is rarely the code. It is a correct fix that
duplicates a teammate's open PR, targets the wrong branch, or lands in nobody's
review queue. All three are visible before you write a line.

**Output:** one PR a teammate can review without asking a question, or a note
saying whose open PR already covers the work.

## When NOT to Use

- The PR is already open and stuck: [pr-shepherd](../pr-shepherd/SKILL.md).
- Branch, stale-PR, or settings cleanup: [repo-hygiene-watch](../repo-hygiene-watch/SKILL.md).
- A solo repo with no other contributors and no PR habit: just commit.

## 1. Recon, before any edit

Takes under a minute. Run it even when the fix is one line and the deadline is now.

```bash
git fetch --prune origin && git status -sb
gh pr list --state open --limit 100 --json number,title,author,baseRefName,headRefName,isCrossRepository,files \
  --jq '.[] | "#\(.number) \(.author.login) \(.headRefName) -> \(.baseRefName)\(if .isCrossRepository then " FORK" else "" end): \(.title) [\([.files[].path] | join(", "))]"'
gh pr list --state merged --limit 20 --json baseRefName --jq '.[].baseRefName' | sort | uniq -c | sort -rn
git ls-files | grep -iE '(^|/)(contributing|codeowners|changelog|agents|claude)(\.[a-z]+)?$|pull_request_template'
```

Read every file the last command prints. If `gh` is unavailable, say the overlap
check did not run; do not imply that nothing overlaps.

## 2. Overlap gate

Compare the files and the behaviour you are about to change with every open PR.

| What you find | Do |
|---|---|
| An open PR already fixes this | Do not open a second one. Run its branch against the reported case (for a FORK, read the diff instead of running a stranger's code), then tell the user the PR number, the result, and what it still needs (reviewer, test, release path). |
| An open PR changes the same lines for another reason | Tell the user. Default: stack on it. Branch from `origin/<their-head>`, pass `--base <their-head>`, and say "Stacked on #N". Never stack on a FORK. If the fix cannot wait, branch from the base and name the conflict in both places. |
| Same file, separate lines | Continue, and name the other PR in your description. |
| Nothing overlaps | Continue. |

## 3. Base and branch

- **Base** is the branch recent merged PRs went into, from the recon count. That
  is often not GitHub's default branch. If the counts are split, read the
  contributing guide; if it is still unclear, ask.
- Branch from the remote tip: `git switch -c <name> origin/<base>`, named like
  the team's recent branches.
- Uncommitted work that was already there belongs to the user. Leave it out,
  stage files by name, and mention it.

## 4. The PR

Push and open it only if the user asked to ship. Otherwise stop here with the
branch and a drafted description.

Fill in the repo's template, keeping its headings. With no template, use these.
Every line is required; write "none" rather than dropping one.

```
Why:           what was wrong, for whom
What changed:  behaviour, not a file list
Tested:        exact command and its result; failures that already exist on <base>
Overlap:       related open PRs (#N), or "none of the N open PRs touch these files"
Rollback:      how to undo it, or "revert this commit"
```

- Pass `--base <base>` explicitly. `gh pr create` otherwise uses the default branch.
- Request the people or team CODEOWNERS names for the changed files.
- Add the changelog entry if recent merged PRs did.

## 5. Read it back, then stop

```bash
gh pr view <n> --json baseRefName,files,reviewRequests,statusCheckRollup
```

Confirm the base, that only your files are listed, and that a reviewer is
requested. Report the link, the reviewer, and the check state as it is now.
Merging is the team's decision.

## Common Mistakes

- **Skipping recon because the fix is tiny.** Small obvious bugs are the ones a
  teammate has most likely already fixed.
- **Branching from wherever the checkout happens to be.** The current branch says
  nothing about where the team merges.
- **A free-form description when a template exists.** Reviewers look for its
  headings, and some teams enforce them.
