# Jira → GitLab CE / GitHub — Universal Project Management Kit

A reusable, **project-agnostic** kit for replacing Jira with **GitLab Community Edition (CE)** *or* **GitHub** across any engineering team (Mobile, Web, Backend, QA, DevOps) at **$0 extra license cost**.

Everything here works the same way on both platforms: the labels, the 6-stage `workflow::*` board, `points::*` story points, 2-week sprint milestones, DoR/DoD, and the Jira CSV importer. Only the click paths and CLI commands differ.

---

## Contents

| File | Purpose |
| :--- | :--- |
| [JIRA_TO_GITLAB_CHEATSHEET.md](JIRA_TO_GITLAB_CHEATSHEET.md) | **For Jira Users (Start Here):** Side-by-side "In Jira I do X → in GitLab / GitHub I do Y" guide (Epics, Sprints, Sub-tasks, Points, Status). |
| [ROLE_GUIDES_QA_DEV_PM.md](ROLE_GUIDES_QA_DEV_PM.md) | **Daily Role Guides:** Click-by-click workflows for **QA**, **Developers**, and **PM / Tech Lead** on either platform. |
| [MIGRATION_RUNBOOK.md](MIGRATION_RUNBOOK.md) | **Agent-ready single-file runbook**: asks runtime inputs (project, team roles), adds members, bootstraps labels/board, imports Jira CSV — `glab` or `gh`. |
| [WORKFLOW_AND_BOARDS.md](WORKFLOW_AND_BOARDS.md) | **Team Agile Playbook**: Jira → GitLab CE / GitHub mapping, 6-stage `workflow::*` board, `points::*` story points, 2-week sprints, DoR & DoD. |
| [jira_csv_to_gitlab.py](jira_csv_to_gitlab.py) | **Standalone Python Importer**: dry-run + idempotent Jira CSV → GitLab CE **or GitHub** issue importer (`--platform gitlab\|github`). |
| [.gitlab/](.gitlab) | GitLab issue templates (`Feature`, `Bug`, `Task`, `Spike`) + merge request template. |
| [.github/](.github) | The same templates for GitHub (`ISSUE_TEMPLATE/*.md` + `PULL_REQUEST_TEMPLATE.md`). |

> Filenames keep the original `gitlab` naming so existing links, bookmarks, and agent prompts don't break. Content covers both platforms.

---

## Executive Summary

### What Works Natively (Both Platforms)

| Capability | GitLab CE | GitHub |
| :--- | :--- | :--- |
| Issues + templates | `.gitlab/issue_templates/` | `.github/ISSUE_TEMPLATE/` |
| Sub-tasks | **Child items / Tasks** | **Sub-issues** (or task list) |
| Kanban board | **Issue Board** (1 per project) | **Projects** board (as many views as you like) |
| Sprints | **Milestones** (start + due date) | **Milestones** (due date only) or Projects **Iteration** field |
| Epics / roadmap | `epic::*` labels + tracking issue | `epic::*` labels + tracking issue, or Projects **Roadmap** |
| Story points | `points::*` labels | `points::*` labels, or Projects **number** field |
| Code ↔ ticket linking | Branch from issue, MR, `Closes #id` | Branch from issue, PR, `Closes #id` |
| CLI | `glab` | `gh` |

### Where the Two Platforms Differ (and Our Workarounds)

| Jira Feature | GitLab CE | GitHub | How We Solve It |
| :--- | :--- | :--- | :--- |
| **Epics & Roadmaps** | Premium only | Projects Roadmap is built in | `epic::*` labels + parent Tracking Issue with `- [ ] #id` checklist (progress bar renders on both) |
| **Story Points** | `/weight` is Premium | No native weight | `points::1/2/3/5/8` labels everywhere; GitHub may also use a Projects number field |
| **Sprint start date** | Milestone has start + due | Milestone has **due date only** | Set the start date in the sprint issue/Projects Iteration field, or just track due date |
| **Time tracking** | Native `/estimate`, `/spend` | **Not available** | Post `estimate: 4h` / `spend: 2h` as an issue comment, or a Projects number field |
| **Board columns** | Board columns = labels, drag swaps labels | Board columns = a **single-select field** (Status), drag sets the field | Pick one per platform — see [WORKFLOW_AND_BOARDS.md](WORKFLOW_AND_BOARDS.md#boards-per-platform) |
| **Scoped labels** | Premium auto-swap | n/a (labels are flat) | Drag on the board, or set the single-select field |

---

## Quick Start (3 Paths)

1. **New project (no Jira):** [MIGRATION_RUNBOOK.md](MIGRATION_RUNBOOK.md) Steps 1–3.
2. **Existing GitLab/GitHub project (no Jira):** [MIGRATION_RUNBOOK.md](MIGRATION_RUNBOOK.md) Steps 1–3.4.
3. **Migrating from a Jira CSV backup:** Steps 1–6 using `jira_csv_to_gitlab.py` with `--platform gitlab` (default) or `--platform github`.

### Prerequisites

```bash
# GitLab path
glab auth status

# GitHub path
gh auth status
```

Then commit **both** template folders (`.gitlab/` and `.github/`) to the repo so whichever platform the team lands on has templates ready.
