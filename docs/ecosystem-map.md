# Skill Jar — Ecosystem Map

> Hand-authored routing + composition map for the jar's skills. It carries the
> one thing the generated indexes cannot: the **edges between skills** —
> routing, composition, verification, autonomy, and shared state.
>
> Companion surfaces (do not duplicate them here): [`skills.json`](../skills.json)
> is the generated per-skill index (name / description / path / tags / maturity);
> [core-skills.md](core-skills.md) is the generated list of the self-improvement
> substrate; [evidence-model.md](evidence-model.md) defines the metadata fields.
> This map is **not generated** — update §5 when a skill is added or renamed.

## How to read this

The jar is an agent operating system. Skills are executable capabilities;
[`skills.json`](../skills.json) is the routing index; category folders are
installable plugins; the agent packs ([development](../development/agents/manifest.json),
[systems-design](../systems-design/agents/manifest.json)) are reusable worker
roles; `agent-state/` is durable loop memory; [`scripts/audit-jar.py`](../scripts/audit-jar.py)
is the quality gate; [AGENTS.md](../AGENTS.md) is the safety constitution.

A fresh agent should: (1) pick the skill from §1, (2) check the pipeline it
belongs to in §2, (3) confirm the autonomy/human-gate posture in §3, (4) treat
every dependency in §4 as optional unless marked bundled, and (5) use the
canonical roles and state files in §5–§6 instead of inventing new ones.

## 1. Routing — which skill for which intent

Pick by the **shape of the request**, not by keyword. Each row also names what
NOT to use, so overlapping skills stay disambiguated.

| The user wants to… | Use | Not |
|---|---|---|
| Fix one known bug | the host's `bugfix` / your debugger (external) | a loop skill |
| Root-cause ONE hard bug of unknown cause | [diagnose-loop](../development/diagnose-loop/SKILL.md) | bug-pipeline (that's a backlog) |
| Continuously find→fix→verify many defects | [bug-pipeline](../development/bug-pipeline/SKILL.md) | diagnose-loop (single bug) |
| Harden an existing codebase on measured metrics | [optimization-loop](../development/optimization-loop/SKILL.md) | auto-research, improve-architecture |
| Optimize ONE scalar metric on a frozen harness | [auto-research](../development/auto-research/SKILL.md) | optimization-loop (multi-metric) |
| Deepen shallow modules (human picks direction) | [improve-architecture](../development/improve-architecture/SKILL.md) | optimization-loop (automated) |
| Get a first-principles reshape plan for a subsystem I own | [rebuild-panel](../development/rebuild-panel/SKILL.md) | clean-room (full rewrite), improve-architecture (one module), arch-drift-watch (continuous) |
| Get continuous early warning on architecture drift | [arch-drift-watch](../development/arch-drift-watch/SKILL.md) | improve-architecture (it decides) |
| Safely remove confirmed-dead code | [dead-code-reaper](../development/dead-code-reaper/SKILL.md) | improve-architecture (live code) |
| Collapse live over-engineering, behavior-identical | [simplify-loop](../development/simplify-loop/SKILL.md) | improve-architecture (seams/reshape), optimization-loop (behavior change) |
| Raise test coverage one module per cycle | [test-backfill-loop](../development/test-backfill-loop/SKILL.md) | unit-test-quality (judging tests) |
| Judge / repair / reject existing or slop tests | [unit-test-quality](../development/unit-test-quality/SKILL.md) | test-backfill-loop (a loop) |
| Build a NEW custom loop (job ≠ the named loops) | [loop-engineer](../development/loop-engineer/SKILL.md) | the specialized loops |
| Get ONE paste-ready prompt that loops work against a real reference bar | [gauntlet-loop](../development/gauntlet-loop/SKILL.md) | loop-engineer (persistent repo loop), review-panel (diff review) |
| Explore a feature/component design (design-it-twice) | [design-panel](../development/design-panel/SKILL.md) | design-system (whole system) |
| Adversarial multi-lens review of a diff/branch/PR | [review-panel](../development/review-panel/SKILL.md) | bug-pipeline (continuous) |
| Recover the exact continuation after interrupted repository work | [handoff-recovery](../development/handoff-recovery/SKILL.md) | plan-prune (fragmented plans), diagnose-loop (incident remediation) |
| Reconstruct which runtime path handled one bounded operation | [runtime-path-forensics](../development/runtime-path-forensics/SKILL.md) | diagnose-loop (repair), instrument-observability (add telemetry), production-readiness (launch gate) |
| Explain how one bounded subsystem actually works | [subsystem-explanation](../development/subsystem-explanation/SKILL.md) | runtime-path-forensics (one observed operation), change-impact-proof (change effects), diagnose-loop (root cause), improve-architecture (redesign) |
| Prove rendered parity against a visual reference | [visual-parity-proof](../development/visual-parity-proof/SKILL.md) | unit-test-quality (test implementation), review-panel (broad review), production-readiness (release gate) |
| Trace downstream effects and prove a specific change safe | [change-impact-proof](../development/change-impact-proof/SKILL.md) | review-panel (broad review), diagnose-loop (root cause), production-readiness (launch gate) |
| Reconcile conflicting or changing claims into a durable provenance ledger | [decision-evidence-ledger](../development/decision-evidence-ledger/SKILL.md) | verification-evidence-plan (future checks), architecture-decision-loop (making an architecture choice) |
| Turn an exact claim into a runnable evidence plan | [verification-evidence-plan](../development/verification-evidence-plan/SKILL.md) | change-impact-proof (unknown surfaces), unit-test-quality (test implementation), review-panel (broad review), production-readiness (launch gate) |
| Add observability/telemetry to an app | [instrument-observability](../development/instrument-observability/SKILL.md) | diagnose-loop (it debugs) |
| Reconcile fragmented/stale planning docs | [plan-prune](../development/plan-prune/SKILL.md) | sprint-ticket-runner (it executes) |
| Pin WHAT before code as a living, validated spec | [spec-driven-change](../development/spec-driven-change/SKILL.md) | design-panel/clean-room (design), autonomous-advisor/sprint-ticket-runner (execution), plan-prune (stale prose) |
| Run a long multi-ticket sprint from a board | [sprint-ticket-runner](../development/sprint-ticket-runner/SKILL.md) | autonomous-advisor (single PRP pass) |
| Hands-off execute a complete PRP | [autonomous-advisor](../development/autonomous-advisor/SKILL.md) | sprint-ticket-runner, clean-room |
| Reimplement / port / clone an existing codebase | [clean-room](../development/clean-room/SKILL.md) | autonomous-advisor (no analysis pass) |
| Harden a skill against agent rationalizations | [skill-forge](../development/skill-forge/SKILL.md) | loop-engineer (code loop) |
| Add/import one skill into this jar | [add-to-jar](../development/add-to-jar/SKILL.md) | skill-forge (authoring) |
| Architect a brand-new product/service before code exists | [greenfield-architecture](../systems-design/greenfield-architecture/SKILL.md) | guardrail-forge (established repo), design-panel (one feature) |
| Resolve ONE load-bearing architecture choice (ADR) | [architecture-decision-loop](../systems-design/architecture-decision-loop/SKILL.md) | design-panel (feature design), greenfield-architecture (whole intake) |
| Enforce an established repo's architecture with validators | [guardrail-forge](../development/guardrail-forge/SKILL.md) | arch-drift-watch (after the pack exists), improve-architecture (one-shot review) |
| Design a whole system / size a topology | [design-system](../systems-design/design-system/SKILL.md) | design-panel (one feature) |
| Pin an API contract (retries/versioning/errors) | [api-design](../systems-design/api-design/SKILL.md) | design-system, data-store-selection |
| Choose the data layer from access patterns | [data-store-selection](../systems-design/data-store-selection/SKILL.md) | design-system, api-design |
| Gate a service for launch (SLOs/runbooks/drills) | [production-readiness](../systems-design/production-readiness/SKILL.md) | design-system (it designs) |
| Ship one change into a repo others work in | [team-change-flow](../collaboration/team-change-flow/SKILL.md) | pr-shepherd (PR already open), review-panel (reviewing a diff) |
| Get a queue of open PRs unstuck | [pr-shepherd](../collaboration/pr-shepherd/SKILL.md) | sprint-ticket-runner (your own tickets), review-panel (one diff) |
| Clean up branches, stale PRs, or repo settings | [repo-hygiene-watch](../collaboration/repo-hygiene-watch/SKILL.md) | dead-code-reaper (code), arch-drift-watch (architecture) |

The four well-modelled overlap clusters (copy this discipline when adding
skills): **defect triad** diagnose-loop ↔ bug-pipeline ↔ optimization-loop;
**improvement triad** optimization-loop ↔ auto-research ↔ improve-architecture;
**test pair** test-backfill-loop ↔ unit-test-quality; **detector→actor**
arch-drift-watch → improve-architecture / dead-code-reaper; **reduce pair**
dead-code-reaper (removes unreachable code) ↔ simplify-loop (collapses live,
provably single-use over-engineering, behavior-identical). Each names the
others in its "NOT for" boundary.

## 2. Composition — the two backbones

**Loop backbone.** [loop-engineer](../development/loop-engineer/SKILL.md) is the
scaffolding spine (state files, maker≠checker subagents, drivers, gates,
worktree isolation). Six specialized loops run ON it and should be invoked
directly when their job matches — loop-engineer is the builder of last resort,
not a competitor:

```
loop-engineer (scaffold)
  ├─ bug-pipeline        (Hunter → Fixer → Validator over BUG_TRACKER.md)
  ├─ optimization-loop   (audit → fix → measure, metric ratchet)
  ├─ auto-research       (hypothesize → mutate → run → keep/discard, one scalar)
  ├─ dead-code-reaper    (Scout proves dead → Reaper removes → Validator gates)
  ├─ test-backfill-loop  (Scout → Writer characterization tests → Verifier "bite")
  └─ simplify-loop       (Scout proves single-use → Collapser inlines byte-identical → Validator gates)
```

**Design → build → launch backbone (systems-design + autonomous execution).**

```
greenfield-architecture  (empty repo: domain contract → constitution + skeleton; uses design-system + architecture-decision-loop)
      │
      ▼
design-system  ──▶ api-design / data-store-selection  (detail the contract & data layer)
      │
      ▼
design-panel (feature spec)  or  clean-room (port/clone → DESIGN_DOC + PRP)
      │
      ▼
spec-driven-change  (optional WHAT-gate: encode intent as a validated change folder → living openspec/specs/)
      │
      ▼
autonomous-advisor  (execute the PRP or validated change folder hands-off; advisor ≠ verifier)
      │
      ├─▶ review-panel        (adversarial pre-merge review of the branch)
      ├─▶ optimization-loop   (Phase 5 hardening, delegated not reimplemented)
      └─▶ production-readiness (launch gate: SLOs, runbooks, drill)
```

**Decision → enforcement.** [architecture-decision-loop](../systems-design/architecture-decision-loop/SKILL.md)
settles one load-bearing choice into a human-approved ADR and emits Guardrail
*candidates* only for deterministic consequences. [greenfield-architecture](../systems-design/greenfield-architecture/SKILL.md)
runs it per contested choice, then hands the bootstrap repo to
[guardrail-forge](../development/guardrail-forge/SKILL.md), which still starts at
Level 1 read-only discovery (constitution and seed are evidence, not authority)
and after Level 2 approval hands continuing detection to arch-drift-watch.

**Detection → decision.** [arch-drift-watch](../development/arch-drift-watch/SKILL.md)
(continuous, detection-only) files NEW drift and routes it: structural-judgment →
improve-architecture; duplication/dead code → dead-code-reaper. It never decides
or applies a refactor itself.

**Analysis → routing.** [rebuild-panel](../development/rebuild-panel/SKILL.md)
(one-shot, detection-only) answers "what would a from-scratch rebuild change?"
for a subsystem you own and routes every recommendation to its executor:
module depth → improve-architecture (one candidate at a time); collapse /
dead code / hardening → simplify-loop / dead-code-reaper / optimization-loop;
build-class items → the design→build backbone above; a full-rewrite verdict →
clean-room, where the panel stops. It owns no execution state.

**Change → evidence.** [change-impact-proof](../development/change-impact-proof/SKILL.md)
traces one proposed or completed change to its reachable consumers and derives a
read-only safety verdict from decisive assurances. Broad adversarial review stays
with review-panel; root-cause repair stays with diagnose-loop; architecture policy
and continuing drift stay with guardrail-forge and arch-drift-watch; launch
approval stays with production-readiness.

**Operation → runtime path.** [runtime-path-forensics](../development/runtime-path-forensics/SKILL.md)
reconstructs one event-time operation across candidate instances, artifacts,
attempts, correlation edges, clock intervals, and terminal effects. Missing
telemetry routes to instrument-observability; repair routes to diagnose-loop;
unknown change consumers route to change-impact-proof; launch judgment remains
with production-readiness.

**Handoff → continuation.** [handoff-recovery](../development/handoff-recovery/SKILL.md)
reconciles an interrupted task against every relevant worktree, local-change
custody, durable state source, and current check. It emits one read-only
continuation and stops; fragmented planning routes to plan-prune, while incident
repair routes to diagnose-loop.

**Subsystem → explanation.** [subsystem-explanation](../development/subsystem-explanation/SKILL.md)
traces one bounded implementation from composition through control/data flow,
state and effects while keeping declared, source, wired, test, and supplied
runtime proof distinct. One observed operation routes to runtime-path-forensics;
change effects, root-cause repair, and redesign stay with their named owners.

**Reference → visual parity verdict.** [visual-parity-proof](../development/visual-parity-proof/SKILL.md)
compares identity-bound reference/candidate captures under a frozen responsive
surface matrix, rules, transforms, masks, and tolerances. It stops at rendered
evidence; test implementation, broad review, remediation, and release approval
remain with their named owners.

**Claim → evidence plan.** [verification-evidence-plan](../development/verification-evidence-plan/SKILL.md)
turns already-bounded claim fragments into an ordered future run with exact
commands or observations, evidence floors, negative controls, freshness, and
traceability. Unknown impact surfaces go first to change-impact-proof; test
implementation, broad review, and launch decisions remain with their owners.

**Evidence → provenance ledger.** [decision-evidence-ledger](../development/decision-evidence-ledger/SKILL.md)
atomizes conflicting or changing claims into typed, append-only entries with
exact source binding, authority, contradiction links, consumers, revisit
triggers, and owned resolving evidence. Future verification planning stays with
verification-evidence-plan; making an architecture choice stays with
architecture-decision-loop.

**Cross-cutting.** [instrument-observability](../development/instrument-observability/SKILL.md)
produces the telemetry/alerts that [production-readiness](../systems-design/production-readiness/SKILL.md)'s
launch gate consumes (instrument first, then gate). [plan-prune](../development/plan-prune/SKILL.md)
keeps the planning surface canonical *before* [sprint-ticket-runner](../development/sprint-ticket-runner/SKILL.md)
executes it.

**Local commit → team merge.** The collaboration category picks up where the
loops above stop. [team-change-flow](../collaboration/team-change-flow/SKILL.md)
opens the PR, [pr-shepherd](../collaboration/pr-shepherd/SKILL.md) moves it to
merge-ready, a human merges, and [repo-hygiene-watch](../collaboration/repo-hygiene-watch/SKILL.md)
finds what was left behind.

## 3. Autonomy ladder and the human gate

Skills declare one of four autonomy postures. The rule: **compute-spending
execution loops are OFFERED, never auto-launched** — they start only on an
explicit human "go". The human always owns architecture, merge, push, cost, and
any irreversible external action (deploys, publishes, emails). See
[AGENTS.md](../AGENTS.md) for the safety floor.

| Posture | Meaning | Example skills |
|---|---|---|
| detection-only | reads + reports, writes no code | handoff-recovery, subsystem-explanation, visual-parity-proof, runtime-path-forensics, change-impact-proof, decision-evidence-ledger (unless an exact ledger write is requested), verification-evidence-plan, arch-drift-watch (L1), improve-architecture (explore), production-readiness, data-store-selection |
| offers-launch | builds + dry-runs one cycle, then asks before running | bug-pipeline, dead-code-reaper, simplify-loop, optimization-loop, auto-research, test-backfill-loop, loop-engineer, sprint-ticket-runner, pr-shepherd, repo-hygiene-watch (cleanup approved separately), team-change-flow (pushes only when asked to ship) |
| fully-autonomous (gated) | runs the whole pipeline, but behind hard phase gates, a 50-cycle cap, maker≠checker, and no irreversible actions | autonomous-advisor |

`offers-launch` skills MUST present the plan/baseline and wait for a human yes;
they MUST define a stop condition (converged / stalled / budget exhausted / no
work left). A loop skill missing either is a defect.

## 4. Dependencies and adapters — bundled vs external

The jar is **self-contained**: every skill runs from its own `SKILL.md` +
bundled `references/`. The items below are *optional accelerators* — absence is
a clean skip, never a blocker. A fresh jar-only checkout has none of them and
must still work.

| Dependency | Status | Used by (referenced) | Posture |
|---|---|---|---|
| FUGAZI (`fugazi` / `fugazi-mcp`) | external static-analysis CLI/MCP | dead-code-reaper, arch-drift-watch (required for the loop), diagnose-loop, review-panel, auto-research, test-backfill-loop (optional) | if present, use; never run `fugazi fix` unattended |
| MemBerry + `memberry-setup` | external user-global MCP + skill, NOT bundled | optimization-loop, autonomous-advisor, clean-room (all optional) | optional persistence adapter; absent = files-only |
| Superpowers suite | external skills | design-panel, diagnose-loop, review-panel, autonomous-advisor (all bundle a standalone fallback) | optional lineage/accelerators |
| `bugfix`, `tdd`, `to-issues`, `triage`, `writing-plans` | external/global skills, NOT in the jar | named as redirects by loop-engineer, optimization-loop, unit-test-quality, design-system | marked external + carrying a plain fallback (F-5) |

## 5. Skill relationship table

One row per installable skill. Prerequisite = what usually runs first; Hands
off to = what runs after / where output goes; Roles = canonical installable
agent names (from the category `manifest.json`; `—` = scaffolds/bundles its
own or needs none).

| Skill | Cat | Prerequisite | Hands off to | Do-not-duplicate / boundary | Installable roles |
|---|---|---|---|---|---|
| add-to-jar | dev | — | skill-forge (queues RED) | NOT authoring from scratch / bulk import | — |
| arch-drift-watch | dev | loop-engineer | improve-architecture, dead-code-reaper | NOT deciding/removing/hardening | `arch-drift-watcher` |
| auto-research | dev | loop-engineer | — | NOT multi-metric (optimization-loop) | — (harness is the checker) |
| autonomous-advisor | dev | a PRP (from design-panel/clean-room) | optimization-loop, review-panel | NOT without a PRP; NOT a port (clean-room); NOT a ticket sprint (sprint-ticket-runner) | `autonomous-advisor`, `autonomous-verifier` |
| bug-pipeline | dev | loop-engineer | diagnose-loop (deep bug) | NOT one bug; NOT metric hardening | `bug-pipeline-hunter`, `-fixer`, `-validator` |
| change-impact-proof | dev | a concrete proposed or completed change | review-panel (broad review), diagnose-loop (root cause), production-readiness (launch gate) | NOT implementation; NOT broad review; NOT architecture policy/drift; NOT release approval | — |
| handoff-recovery | dev | an interrupted task, resume request, stale handoff, or inherited worktree | the recovered earliest unchecked action; plan-prune (fragmented plans), diagnose-loop (incident remediation) | NOT disaster/data recovery; NOT task execution; NOT plan consolidation; NOT greenfield planning | — |
| subsystem-explanation | dev | a bounded subsystem question, repository/revision, audience, scope, and evidence boundary | runtime-path-forensics (observed operation), change-impact-proof (change effects), diagnose-loop (root cause), improve-architecture (redesign) | NOT impact analysis; NOT incident diagnosis; NOT runtime forensics; NOT redesign or implementation | — |
| visual-parity-proof | dev | bound reference/candidate renderings, owner-approved surface matrix, frozen rules, and capture authority | unit-test-quality (test implementation), review-panel (broad review), production-readiness (release gate) | NOT design or fixing; NOT functional/accessibility/performance testing; NOT source-only review; NOT release approval | — |
| runtime-path-forensics | dev | a bound operation, environment, tenant, time window, and minimum conclusion | diagnose-loop (repair), instrument-observability (missing telemetry), change-impact-proof (unknown consumers), production-readiness (launch gate) | NOT repair/restart; NOT instrumentation; NOT impact discovery; NOT launch approval | — |
| decision-evidence-ledger | dev | bound scope, target, and time window | verification-evidence-plan (next checks), architecture-decision-loop (architecture choice) | NOT architecture choice; NOT task execution; NOT general memory recall; NOT source/config changes; NOT owner contact | — |
| verification-evidence-plan | dev | an exact claim with known impact surfaces | change-impact-proof (unknown surfaces), unit-test-quality (test implementation), review-panel (broad review), production-readiness (launch gate) | NOT execution or scheduling; NOT impact discovery; NOT test implementation; NOT launch approval | — |
| clean-room | dev | (an original codebase) | autonomous-advisor (via PRP) | NOT your own code; NOT a literal transpile | `clean-room-analyzer`, `-researcher`, `-gap-checker`, `-improvement-sweeper`, `-contamination-reviewer` |
| dead-code-reaper | dev | loop-engineer | improve-architecture, diagnose-loop/bug-pipeline | NOT one symbol; NOT live-but-ugly code | `dead-code-reaper-scout`, `-reaper`, `-validator` |
| simplify-loop | dev | loop-engineer; a test suite | improve-architecture (seams), optimization-loop (behavior change) | NOT a seam/reshape; NOT behavior change; NOT dead code | `simplify-loop-scout`, `-collapser`, `-validator` |
| design-panel | dev | — | autonomous-advisor (once a PRP exists) | NOT trivial; NOT whole-system (design-system) | `design-explorer`, `-designer`, `-judge`, `-skeptic` |
| diagnose-loop | dev | a repro | bug-pipeline (backlog) | NOT a known fix; NOT a backlog | `diagnose-investigator`, `-analyst`, `-fixer`, `-verifier` |
| guardrail-forge | dev | an established repo, or a greenfield-architecture bootstrap | arch-drift-watch (continuing detection) | NOT greenfield design (greenfield-architecture); NOT a one-shot review (improve-architecture) | `architecture-explorer`, `policy-maker`, `guardrail-breaker`, `guardrail-verifier` (bundled pack) |
| improve-architecture | dev | — | dead-code-reaper, arch-drift-watch | NOT autonomous hardening; NOT a rewrite (clean-room) | `architecture-explorer`, `-interface-designer`, `-depth-checker` |
| instrument-observability | dev | — | production-readiness (telemetry → launch gate) | NOT live-incident debugging (diagnose-loop) | — |
| loop-engineer | dev | — | the 5 specialized loops | NOT a one-off task; NOT a hardening pass (optimization-loop) | explorer/implementer/verifier templates (in `references/`) |
| optimization-loop | dev | loop-engineer | improve-architecture (judgment) | NOT one bug; NOT single-scalar (auto-research) | — (scaffolds via loop-engineer) |
| plan-prune | dev | — | sprint-ticket-runner (execute), improve-architecture (direction) | NOT new plans; NOT architecture redesign | — |
| rebuild-panel | dev | — | improve-architecture (one candidate at a time), simplify-loop, dead-code-reaper, optimization-loop, test-backfill-loop, design-panel→spec-driven-change→autonomous-advisor (build-class), clean-room (rewrite verdict — route and stop), sprint-ticket-runner (execution board) | NOT a rewrite (clean-room); NOT execution (owners ship); NOT one-module deepening (improve-architecture); NOT continuous detection (arch-drift-watch); NOT an execution ledger (sprint-ticket-runner / plan-prune) | `rebuild-mapper`, `rebuild-lens`, `rebuild-skeptic`, `rebuild-synthesizer` |
| review-panel | dev | a diff/branch/PR | diagnose-loop (deep bug), bug-pipeline (sweep) | NOT a single-file glance; NOT a continuous loop | `review-correctness`, `-security`, `-simplicity`, `-synthesizer` |
| skill-forge | dev | a target skill | loop-engineer (code loop) | NOT a one-line edit; NOT non-skill docs | `skill-forge-pressure-tester`, `-forger`, `-judge`, `-linter` |
| spec-driven-change | dev | design-panel / clean-room (a design), or — | autonomous-advisor, sprint-ticket-runner (consume the change folder); plan-prune (points at openspec/specs/) | NOT design decisions; NOT execution; NOT stale-plan cleanup | — (markdown + 2 bundled optional stdlib scripts) |
| sprint-ticket-runner | dev | plan-prune (clean plan); a worktree mechanism | plan-prune (drift) | NOT a single bug; NOT plan cleanup (plan-prune); NOT a single gated PRP run (autonomous-advisor) | — |
| test-backfill-loop | dev | loop-engineer | diagnose-loop / bug-pipeline (suspected bug → `BUG_TRACKER.md`) | NOT greenfield TDD; NOT judging tests (unit-test-quality) | `test-backfill-scout`, `-writer`, `-verifier` |
| unit-test-quality | dev | TDD (external, optional) | test-backfill-loop, diagnose-loop | NOT continuous backfill; NOT broad hardening | — |
| architecture-decision-loop | sd | a framed load-bearing question | guardrail-forge (candidates), greenfield-architecture (caller) | NOT trivial choices; NOT feature design (design-panel); NOT autonomous approval | — (reuses design-panel's designer/judge/skeptic) |
| api-design | sd | design-system | data-store-selection, production-readiness | NOT topology; NOT store internals | `api-contract-designer`, `api-compatibility-reviewer`, `api-abuse-reviewer` |
| data-store-selection | sd | design-system | api-design, production-readiness | NOT topology; NOT API contract | `data-access-analyst`, `data-store-designer`, `data-gate-reviewer` |
| greenfield-architecture | sd | requirements + a domain/data model; an empty repo | guardrail-forge (bootstrap repo), architecture-decision-loop, design-system | NOT established-repo discovery (guardrail-forge); NOT a refactor (improve-architecture) | — (uses design-system + decision-loop roles) |
| design-system | sd | — | api-design, data-store-selection, production-readiness, design-panel, clean-room | NOT one feature; NOT launch gating | `system-intake-analyst`, `system-topology-designer`, `system-topology-skeptic` |
| production-readiness | sd | design-system | diagnose-loop, optimization-loop | NOT designing the system; NOT live-incident root cause | `readiness-slo-operator`, `readiness-runbook-writer`, `readiness-launch-reviewer` |
| team-change-flow | collab | a change to ship in a shared repo | pr-shepherd | NOT an open PR; NOT cleanup; NOT merging | — |
| pr-shepherd | collab | one or more open PRs | repo-hygiene-watch, review-panel (deep review) | NOT opening PRs; NOT merging; NOT closing stale PRs | — |
| repo-hygiene-watch | collab | a GitHub repo with `gh` access | pr-shepherd (active PRs) | NOT first-push prep; NOT dead code; NOT unapproved deletion | — (bundled read-only script) |

**Verification note.** No skill is another skill's verifier — verification is
*intra-skill* (each skill's own maker≠checker agent roles), never inter-skill.
The one apparent exception (design-system → production-readiness) is a sequential
launch handoff, not a check of design-system's own output. review-panel and
autonomous-advisor's `autonomous-verifier` are the closest the jar comes to a
reusable cross-skill checker.

## 6. Shared state files (`agent-state/`)

Conventions are load-bearing: skills assume these canonical sinks. Do not
cross-file (jar-audit findings ≠ bug-pipeline defects ≠ forge results).

| File | Owner / writer | Readers | Purpose |
|---|---|---|---|
| `loop-state.md` | every loop | restarted loop-agent | the restart spine: done / verify / next |
| `triage-inbox.md` | jar-audit, arch-drift-watch | planning | open structural/skill findings (one block each, runnable verify cmd) |
| `BUG_TRACKER.md` | bug-pipeline hunter; test-backfill suspected-bug sink | fixer, validator | defects: pending → fixed → verified |
| `SKILL_FORGE_TRACKER.md` | skill-forge | forge cycles | per-skill RED→GREEN→REFACTOR queue |
| `decisions.md` | any loop | humans, restarts | choices + human-decision items + rationale |
| `failed-attempts.md` | any maker/checker | future cycles | append-only; never deleted |
| `completed.md` | any loop | restarts | durable record of finished work |
| `skill-usage.md` | generated agent hooks | skill-forge | usage/error evidence → improvement candidates |
| `ARCH_BASELINE.json` | arch-drift-watch | the watcher | committed structural baseline to diff against (runtime) |
| `DEAD_CODE_LEDGER.md` | dead-code-reaper | reaper, validator | proven-dead clusters (runtime) |
| `SIMPLIFICATION_LEDGER.md` | simplify-loop | collapser, validator | proven single-use collapse candidates (runtime) |
| `COVERAGE_TARGETS.md` | test-backfill-loop | writer, verifier | chosen coverage targets (runtime) |
| `PR_QUEUE.md` | pr-shepherd | later cycles | one row per open PR: state, whose move, last reminder (runtime) |
| `REPO_HYGIENE.md`, `REPO_HYGIENE_BASELINE.json` | repo-hygiene-watch | later cycles, the user | new hygiene findings, and the ones the user has accepted (runtime) |
| `sprint/` | sprint-ticket-runner | restarts | board, tickets, parallelism map, handoff (runtime) |

## 7. Core / self-improvement substrate

The 7 `core: true` skills form the jar's maintenance system: **loop-engineer**
is the loop spine the loop family builds on; **skill-forge** hardens any skill
against rationalizations; and **bug-pipeline**, **diagnose-loop**, **review-panel**,
**test-backfill-loop**, and **auto-research** are the dogfooded/linted exemplars.
(**add-to-jar** is the *non-core* intake path — drop a skill → `sync-jar.py` →
`audit-jar.py`.) [core-skills.md](core-skills.md) is the authoritative list, with
maturity and evidence. Keep the core set on a fork to retain the jar's ability to
audit, test, review, and improve itself.

## 8. Gates — how the jar verifies itself

The single gate is [`scripts/audit-jar.py`](../scripts/audit-jar.py) (exits 0/1,
also run by CI). It validates: frontmatter parses with name/description; every
description carries a "use when" trigger; skill name == directory; every relative
Markdown link resolves; every `.py` compiles and the scaffolder stays idempotent;
and the three generated artifacts are in sync — [`skills.json`](../skills.json)
(`gen-index.py --check`), plugin manifests (`gen-plugins.py --check`), and the
agent packs (`gen-agent-packs.py --check`). Both `add-to-jar` and `skill-forge`'s
LINT stage terminate in this gate. It does **not** see inside fenced code blocks,
so bundled-template names and embedded examples are out of its current scope —
see [`agent-state/decisions.md`](../agent-state/decisions.md) for proposed
narrow extensions.

Never weaken, skip, or loosen a check to make it pass; a genuinely-wrong check is
a logged human-decision item, not a silent edit.
