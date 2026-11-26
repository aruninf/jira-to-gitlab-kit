# Jira-Style Agile Workflow on GitLab CE

A universal Agile/Scrum playbook for running **Sprints, Boards, Story Points, Epics, and Ceremonies** on **GitLab Community Edition (CE)** for any project.

---

## 1. Concept Mapping (Jira -> GitLab CE)

| Jira Concept | GitLab CE Equivalent | Notes |
| :--- | :--- | :--- |
| **Epic** | `epic::*` label + Tracking Issue | Use a parent Tracking Issue with `- [ ] #id` task list for % completion. |
| **Sprint** | **Milestone** (`Sprint 1`, `Sprint 2`) | 2-week timebox with start/due dates. |
| **Release / Version** | **GitLab Release / Tag** (`v1.0.0`) | Keeps product releases separate from sprint milestones. |
| **Story / Bug / Task / Spike** | Issue Templates + `type::*` labels | Standardized acceptance criteria and DoD checklists. |
| **Sub-tasks** | **Tasks** (native child items) | Built-in child checklist items inside any GitLab 17.x Issue. |
| **Story Points** | `points::1`, `2`, `3`, `5`, `8` labels | Replaces Premium-only `/weight`. |
| **Time Tracking** | `/estimate 4h` & `/spend 2h` | Native quick actions on every issue. |
| **Board** | **Issue Board** (`workflow::*` columns) | Dragging cards between columns swaps labels automatically. |

---

## 2. The 6-Stage Workflow Board

1. **`workflow::backlog`** — Candidate issues; awaiting refinement.
2. **`workflow::ready`** — Definition of Ready met; ready for Sprint Planning.
3. **`workflow::in-progress`** — Branch created; active development.
4. **`workflow::in-review`** — Merge Request open; peer code review.
5. **`workflow::qa-testing`** — Merged to staging/dev; QA verifying on target devices/environments.
6. **`workflow::done`** — Verified and closed (auto-closed via MR `Closes #<id>`).
*(Plus `workflow::blocked` when waiting on an external dependency.)*

---

## 3. Story Point Scale (`points::*`)

| Label | Typical Effort | Scope |
| :--- | :--- | :--- |
| `points::1` | < 2 hours | Copy tweak, icon, small config/lint fix. |
| `points::2` | Half day | Straightforward bug fix or small UI/API change. |
| `points::3` | 1–2 days | Standard feature slice with tests. |
| `points::5` | 3–4 days | Multi-layer feature (UI + state/API + tests). |
| `points::8` | Full sprint | Large cross-cutting feature; split further if > 8. |

---

## 4. 2-Week Sprint Cadence

1. **Backlog Refinement (Mid-sprint):** Clarify acceptance criteria, apply `points::*`, move to `workflow::ready`.
2. **Sprint Planning (Monday, Week 1):** Assign `workflow::ready` issues to active Milestone and owners (`/assign @user`).
3. **Daily Standup (15 min):** Review `workflow::in-progress` and `workflow::blocked` on the Issue Board.
4. **Sprint Demo & Retro (Friday, Week 2):** Demo `workflow::done` items; log retro action items as `type::task`.

---

## 5. Definition of Ready (DoR) & Definition of Done (DoD)

**DoR (Before entering a Sprint):**
- Clear user story or problem statement + testable Acceptance Criteria.
- Design/API contract linked (if applicable).
- Estimated with `points::*` and dependencies identified.

**DoD (Before closing an Issue):**
- Automated tests and static analysis pass.
- Merge Request reviewed, approved, and merged.
- Verified by QA in staging/target environment.
