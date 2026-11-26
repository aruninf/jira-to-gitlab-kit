# Jira to GitLab CE — Universal Project Management Kit

A reusable, **project-agnostic** kit for replacing Jira with self-hosted **GitLab Community Edition (CE)** across any engineering team (Mobile, Web, Backend, QA, DevOps) at **$0 extra license cost**.

---

## Contents

| File | Purpose |
| :--- | :--- |
| [JIRA_TO_GITLAB_CHEATSHEET.md](JIRA_TO_GITLAB_CHEATSHEET.md) | **For Jira Users (Start Here):** Side-by-side "In Jira I do X -> In GitLab click Y" guide (Epics, Sprints, Sub-tasks, Points, Status). |
| [ROLE_GUIDES_QA_DEV_PM.md](ROLE_GUIDES_QA_DEV_PM.md) | **Daily Role Guides:** Simple click-by-click workflows for **QA**, **Developers**, and **PM / Tech Lead**. |
| [MIGRATION_RUNBOOK.md](MIGRATION_RUNBOOK.md) | **Agent-ready single-file runbook**: asks runtime inputs (project, team roles: Lead, Frontend, Backend, QA), adds members, bootstraps labels/board, and imports Jira CSV. |
| [WORKFLOW_AND_BOARDS.md](WORKFLOW_AND_BOARDS.md) | **Team Agile Playbook**: Jira-to-GitLab CE mapping, 6-stage `workflow::*` board, `points::*` story points, 2-week sprint ceremonies, DoR & DoD. |
| [jira_csv_to_gitlab.py](jira_csv_to_gitlab.py) | **Standalone Python Importer**: dry-run + idempotent Jira CSV -> GitLab CE issue importer via `glab api`. |

---

## Executive Summary (For Leadership / CTO)

### What Works Natively in GitLab CE
- **Issues & Templates** (`Story`, `Bug`, `Task`, `Spike`) + **Child Tasks** (sub-tasks inside an issue)
- **Issue Board** (1 board per project with drag-and-drop `workflow::*` columns)
- **Milestones** (2-week Sprints with start/due dates and completion %)
- **Time Tracking** (`/estimate` and `/spend` quick actions)
- **Code-to-Ticket Traceability** (branch creation, MR auto-linking, `Closes #id` on merge, CI status)

### What Jira Features Are Paid-Only in GitLab (and Our Zero-Cost Workarounds)

| Jira Feature | Why Not Native in GitLab CE | How We Solve It Cleanly |
| :--- | :--- | :--- |
| **Epics & Roadmaps** | Requires GitLab Premium | `epic::*` labels + parent Tracking Issue with `- [ ] #id` checklist |
| **Story Points (`/weight`) & Burndowns** | Requires GitLab Premium | `points::1`, `points::2`, `points::3`, `points::5`, `points::8` labels + `glab` sprint summary |
| **Iterations vs Releases** | Iterations require Premium | **Milestones** = 2-week Sprints; **GitLab Releases / Tags** = Product Versions |
| **Strict Scoped Labels** | Auto-swap in sidebar requires Premium | Move cards on the **Issue Board** (CE swaps list labels on drag-and-drop) |
| **Multiple Boards per Project** | 1 board per project in CE | 1 `workflow::*` board per repo with saved filter URLs (Milestone / Assignee / `workstream::*`) |

---

## Quick Start (3 Paths)

1. **New GitLab Project (No Jira):** Follow Steps 1–3 in [MIGRATION_RUNBOOK.md](MIGRATION_RUNBOOK.md).
2. **Existing GitLab Project (No Jira):** Follow Steps 1–3.4 in [MIGRATION_RUNBOOK.md](MIGRATION_RUNBOOK.md).
3. **Migrating from Jira CSV Backup:** Follow Steps 1–6 in [MIGRATION_RUNBOOK.md](MIGRATION_RUNBOOK.md) using [jira_csv_to_gitlab.py](jira_csv_to_gitlab.py).
