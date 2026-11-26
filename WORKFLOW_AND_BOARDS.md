# Jira-Style Agile Workflow on GitLab CE & GitHub

A universal Agile/Scrum playbook for running **Sprints, Boards, Story Points, Epics, and Ceremonies** on **GitLab Community Edition (CE)** or **GitHub** for any project. Same labels, same 6 stages, same ceremonies — pick the platform you already pay nothing for.

---

## 1. Concept Mapping (Jira → GitLab CE / GitHub)

| Jira Concept | GitLab CE | GitHub | Notes |
| :--- | :--- | :--- | :--- |
| **Epic** | `epic::*` label + Tracking Issue | same | Parent issue with `- [ ] #id` children renders a progress bar on both. |
| **Sprint** | **Milestone** (`Sprint 1`) with start + due date | **Milestone** (due date only) or Projects **Iteration** field | GitLab has no iteration field in CE either — Milestone is the shared answer. |
| **Release / Version** | **Release / Tag** (`v1.0.0`) | **Release / Tag** (`v1.0.0`) | Keep product releases out of sprint milestones. |
| **Story / Bug / Task / Spike** | Issue templates + `type::*` labels | same | Templates live in `.gitlab/issue_templates/` and `.github/ISSUE_TEMPLATE/`. |
| **Sub-tasks** | **Tasks** (child items) | **Sub-issues** | Both show parent/child progress. |
| **Story Points** | `points::1,2,3,5,8` labels | same, or a Projects number field | `/weight` (GitLab) and native weight (GitHub) don't exist on the free path. |
| **Time Tracking** | `/estimate 4h`, `/spend 2h` | ✗ none — comment `estimate: 4h` | The one place GitHub is genuinely behind. |
| **Board** | **Issue Board** (labels = columns) | **Projects** board (single-select = columns) | See [Boards per Platform](#boards-per-platform). |
| **Roadmap** | ✗ Premium | **Projects → Roadmap** view | `epic::*` labels work on both; GitHub gives you the timeline for free. |

---

## 2. The 6-Stage Workflow

1. **`workflow::backlog`** — Candidate issues; awaiting refinement.
2. **`workflow::ready`** — Definition of Ready met; ready for Sprint Planning.
3. **`workflow::in-progress`** — Branch created; active development.
4. **`workflow::in-review`** — Merge/pull request open; peer code review.
5. **`workflow::qa-testing`** — Merged to staging/dev; QA verifying.
6. **`workflow::done`** — Verified and closed (auto-closed via `Closes #<id>`).
*(Plus `workflow::blocked` when waiting on an external dependency.)*

### Boards per Platform

Pick **one source of truth per platform** and never maintain both by hand.

| | GitLab CE | GitHub |
| :--- | :--- | :--- |
| **Columns come from** | The `workflow::*` **label** | A **single-select field** (built-in `Status`, or a custom `Workflow` field) |
| **Moving a card** | Drag → swaps the `workflow::*` label | Drag → sets the field value |
| **Setup** | **Plan → Issue boards → New board**, add one column per `workflow::*` label, in order | **Projects → New project → Board layout**, set columns to the Status options, then **+ Add item** / auto-add the repo |
| **Filtering** | Saved board scopes (Milestone, Assignee, `workstream::*`) | Saved **views** — unlimited, filtered by milestone, label, assignee |
| **Which to trust** | Label (that's what the board writes) | **Status field.** The importer's `workflow::*` labels are just a snapshot of where Jira left off — useful as filters, not as the board |

> If your team would rather stay 100% label-driven on GitHub, skip Projects and use saved issue filters (`is:open label:"workflow::in-progress"`) — you lose drag-and-drop but keep one source of truth.

---

## 3. Story Point Scale (`points::*`)

| Label | Typical Effort | Scope |
| :--- | :--- | :--- |
| `points::1` | < 2 hours | Copy tweak, icon, small config/lint fix. |
| `points::2` | Half day | Straightforward bug fix or small UI/API change. |
| `points::3` | 1–2 days | Standard feature slice with tests. |
| `points::5` | 3–4 days | Multi-layer feature (UI + state/API + tests). |
| `points::8` | Full sprint | Large cross-cutting feature; split further if > 8. |

*GitHub alternative:* a Projects **number** field `Story Points` gives free sprint totals in Insights charts; keep the label too if you want the value visible on the issue itself.

---

## 4. 2-Week Sprint Cadence

1. **Backlog Refinement (mid-sprint):** clarify acceptance criteria, apply `points::*`, move to `workflow::ready`.
2. **Sprint Planning (Monday, Week 1):** assign `workflow::ready` issues to the active Milestone and owners.
3. **Daily Standup (15 min):** review `in-progress` + `blocked` on the board.
4. **Sprint Demo & Retro (Friday, Week 2):** demo `done` items; log retro actions as `type::task`.

| Step | GitLab CE | GitHub |
| :--- | :--- | :--- |
| Assign owner | `/assign @user` or sidebar **Assignee** | sidebar **Assignees** (no quick action) |
| Sprint progress | **Plan → Milestones → Sprint 1** (`%` complete) | **Issues → Milestones → Sprint 1** (`%` complete) |
| Points in a sprint | `glab issue list --milestone "Sprint 1" --all` then sum labels | Projects Insights chart on the `Story Points` field, or the label list |

---

## 5. Definition of Ready (DoR) & Definition of Done (DoD)

**DoR (before entering a Sprint):**
- Clear user story or problem statement + testable Acceptance Criteria.
- Design/API contract linked (if applicable).
- Estimated with `points::*` and dependencies identified.

**DoD (before closing an issue):**
- Automated tests and static analysis pass.
- Merge/pull request reviewed, approved, and merged.
- Verified by QA in staging/target environment.
