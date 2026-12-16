---
name: pr-shepherd
description: "Loop that moves a queue of open pull requests toward merge-ready. Each cycle works out whose move each PR is, does only the moves that are yours, and leaves a per-PR record so the next cycle neither repeats work nor nags. Use when asked to go through open PRs, clear or babysit the PR queue, get PRs unstuck, fix a stacked PR after its parent merged, or run recurring PR follow-up. NOT for opening a new PR (use team-change-flow), a deep review of one diff (use review-panel), closing stale PRs or deleting branches (use repo-hygiene-watch), or merging, which stays with a human."
tags:
  - collaboration
  - github
  - loop
---

# PR Shepherd

Most PRs stall because nobody is sure whose move it is. This loop answers that
for every open PR, makes the moves that are yours, and hands back a short list
of the ones that are not.

**Output:** an updated `agent-state/PR_QUEUE.md` and a report grouped by whose
move it is, with the user's own decisions first.

## When NOT to Use

- Opening a new PR: [team-change-flow](../team-change-flow/SKILL.md).
- Closing stale PRs or deleting branches: [repo-hygiene-watch](../repo-hygiene-watch/SKILL.md).
- A deep review of one diff: the `review-panel` skill, if installed.

## The cycle

1. **Read** `agent-state/PR_QUEUE.md`, then `git fetch --prune origin`.
2. **Collect** for each open PR:
   ```bash
   gh pr view <n> --json number,author,baseRefName,headRefName,headRefOid,isDraft,mergeable,mergeStateStatus,reviews,reviewRequests,reviewDecision,statusCheckRollup,comments,updatedAt
   ```
   Unresolved threads come from the GraphQL `reviewThreads` field.
3. **Skip** a PR whose head commit, reviews, comments, checks, and base are all
   unchanged since its last record.
4. **Classify** with the table below. The first matching row wins.
5. **Act** on rows that are yours, one PR at a time, in its own worktree.
6. **Verify.** Run the repo's tests on the new head. Have a separate agent check
   any code change against the comment or failure that prompted it before you push.
7. **Record and report.**

| State | Whose move | Action |
|---|---|---|
| Draft | Author | None |
| Base branch's own PR has merged | Yours, if your PR | Move the stack (below) |
| Merge conflict | Yours, if your PR | Merge or rebase as the repo does, keep both sides' intent, rerun tests |
| Failing check | Yours, if your PR | Read the log and fix the cause. Rerun only with evidence that the failure is unrelated, and once |
| Unanswered review comments | Yours, if your PR | Handle each one (below) |
| Approved, but commits were added since | Reviewer | Ask for another look and name the new commits |
| Waiting for review | Reviewer | One reminder per head commit, and only if nobody has asked in the last working day. A second one only when the user asks |
| Approved at the current head, checks green | **User** | Report as ready to merge |

**A teammate's PR:** never push to their branch. Leave one comment with the exact
failing line and the likely fix, unless one already says it. Telling only the
user leaves the author unaware.

## Four facts to check, not assume

**Behind is not broken.** A branch that lacks newer commits from its base does
not delete them when merged. Judge a PR by its three-dot diff,
`git diff origin/<base>...origin/<head>`; the two-dot form shows the base's newer
work as deletions. Update a branch only for a real conflict or a rule requiring
it to be current, because a needless push reruns checks and can void an approval.

**An approval covers one commit.** Compare `reviews[].commit.oid` with
`headRefOid`. If they differ, read `git log <approved>..<head>` and report the PR
as "approved before <commits>", never as "approved". If those commits contradict
the description or the review, that is a question for the user.

**A squash-merged parent leaves its child holding old commits.** The conflict
this shows against the base is leftover history, not a product decision. Replay
only the child's own commits:

```bash
git switch <child> && git merge --ff-only origin/<child>   # stop if this fails: the branches diverged
old=$(git rev-parse origin/<child>)                    # what you built on; do not fetch again before the push
git rebase --onto origin/<base> <parent-tip> <child>   # parent-tip: the merged PR's headRefOid
git diff origin/<base>...<child>                       # must show only the child's change
git push --force-with-lease=<child>:$old origin <child>   # your own branch; rejected if anyone pushed since
gh pr edit <n> --base <base>
```

**The remote may be ahead of you.** Teammates push to PR branches. Fetch and keep
their commits before you push.

## Review comments

Check each claim against the code before acting on it.

- **Right:** fix it, and reply with the commit.
- **Wrong:** change nothing, and reply with the evidence, such as the value the code returns.
- **A product or policy choice:** ask the user. Do not settle it in code, not even partly.

Leave threads for the reviewer to resolve unless the team does otherwise.

## State: `agent-state/PR_QUEUE.md`

One row per PR; overwrite the row each cycle.

```
| PR | Head | Base | State | Whose move | Last action | Last reminder |
```

If the repo does not track `agent-state/`, keep the file outside the checkout so
it never ends up in someone's PR.

## Autonomy and stopping

- **Level 1 (default):** classify, then draft every reply and push for approval.
- **Level 2:** push to the user's own PR branches, and post replies, reminders,
  and comments on teammates' PRs. Needs a clear yes;
  "move along what you can" counts for that run only.
- **Never:** merge, approve, dismiss a review, push to someone else's branch, or
  force-push a shared one.

Stop when every PR is waiting on someone else. Stop on a PR after two failed
fixes for the same cause and report it. Run one cycle by hand before offering a
schedule, and start a schedule only when the user says yes.

## Report

```
Needs you:    #N  the decision, with your recommendation
Ready:        #N  approved at <sha>, checks green
Waiting on:   #N  person, for what, since when
Moved:        #N  what changed, and the test result
```

Give check results for the current head only. If no run exists for it, say so.
