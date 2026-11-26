# Jira → GitLab CE / GitHub — Agent & Team Migration Runbook

> **Universal Runbook:** works for **any project** (new repo, existing repo, or Jira CSV migration) on **GitLab CE** or **GitHub**. Set `PLATFORM=gitlab` or `PLATFORM=github` once and the rest of the commands follow.

---

## Agent Execution Protocol (Ask First, Then Execute)

When an AI Agent executes this runbook, **collect all runtime inputs from the user before running any write commands**:

1. **Platform & Target Project**
   - `PLATFORM`: **gitlab** | **github**
   - Host URL (e.g. `https://gitlab.example.com`, `https://github.com`)
   - Mode: **New project** | **Existing project** | **Jira CSV migration**
   - Project path: `group/project` (GitLab) or `owner/repo` (GitHub)
2. **Team Roster & Roles (Required)**
   Ask who fills each role, their platform `@username`, and (if migrating) their Jira display name or email:
   - **Tech Lead / PM** → GitLab `40` Maintainer · GitHub **Admin** / **Maintain**
   - **Frontend / Mobile Engineer(s)** → GitLab `30` Developer · GitHub **Write**
   - **Backend Engineer(s)** → GitLab `30` Developer · GitHub **Write**
   - **QA Engineer(s)** → GitLab `30` Developer or `20` Reporter · GitHub **Write** or **Triage**
   - **Optional:** Design / DevOps + fallback assignee for Jira tickets with no matching user
3. **Migration Scope (only if Jira CSV provided)**
   - Path to the Jira CSV export (e.g. `jira-export.csv`)
   - Scope: **Active + Backlog only** (`status != Done/Closed`, recommended) or **All tickets**
   - Confirm **dry-run first** (`DRY_RUN=1`) before creating issues

---

## Step 1: Verify CLI & Project

```bash
# GitLab
glab auth status
glab api "projects/<GROUP>%2F<PROJECT>"      # URL-encode group/project

# GitHub
gh auth status
gh repo view <OWNER>/<REPO> --json name,visibility,isArchived
```

Creating a new project:

```bash
# GitLab
glab repo create <GROUP>/<PROJECT> --private

# GitHub
gh repo create <OWNER>/<REPO> --private --add-readme
```

---

## Step 2: Add Team Members

```bash
# GitLab — 20=Reporter, 30=Developer, 40=Maintainer
glab api "users?username=<USERNAME>"
glab api -X POST "projects/<GROUP>%2F<PROJECT>/members" \
  -f user_id=<USER_ID> -f access_level=30

# GitHub — pull=Triage, push=Write, maintain=Maintain, admin=Admin
gh api "users/<USERNAME>" --jq .login
gh api -X PUT "repos/<OWNER>/<REPO>/collaborators/<USERNAME>" -f permission=push
```

> If a user already inherits access from a parent group/org, `409 Conflict` (GitLab) or `201` on an existing collaborator (GitHub) is expected — safe to ignore.

---

## Step 3: Bootstrap Templates, Labels, Milestone & Board

### 3.1 Issue & MR/PR Templates

Commit **both** folders so either platform works:

- GitLab: `.gitlab/issue_templates/` (`Feature.md`, `Bug.md`, `Task.md`, `Spike.md`) + `.gitlab/merge_request_templates/Default.md`
- GitHub: `.github/ISSUE_TEMPLATE/` (same four, with `name`/`about`/`labels` front matter) + `.github/PULL_REQUEST_TEMPLATE.md`

Use `/label ~"points::3"` in GitLab templates, not `/weight` (Premium-only). GitHub templates can't run quick actions — set labels in the front matter instead.

### 3.2 Create Standard Labels (Idempotent, Both Platforms)

```bash
export PLATFORM=github          # or gitlab
export REPO="<OWNER>/<REPO>"    # or "<GROUP>/<PROJECT>"

LABELS=(
  "workflow::backlog|6B7280|Unprioritized / grooming"
  "workflow::ready|3B82F6|Sprint ready (DoR met)"
  "workflow::in-progress|F59E0B|Active engineering"
  "workflow::in-review|8B5CF6|MR/PR under review"
  "workflow::qa-testing|EC4899|QA verification"
  "workflow::blocked|EF4444|Blocked on dependency"
  "workflow::done|10B981|Merged & verified"
  "type::story|6366F1|User story"
  "type::bug|DC2626|Defect / regression"
  "type::task|64748B|Engineering task"
  "type::spike|0EA5E9|Timeboxed R&D"
  "priority::P0-blocker|991B1B|Drop everything"
  "priority::P1-critical|EF4444|Sprint critical"
  "priority::P2-major|F59E0B|Standard priority"
  "priority::P3-minor|94A3B8|Low priority"
  "points::1|E0F2FE|Story Points: 1 (< 2h)"
  "points::2|BAE6FD|Story Points: 2 (Half day)"
  "points::3|7DD3FC|Story Points: 3 (1-2 days)"
  "points::5|38BDF8|Story Points: 5 (3-4 days)"
  "points::8|0284C7|Story Points: 8 (Full sprint)"
  "workstream::frontend|8B5CF6|Frontend / Mobile UI"
  "workstream::backend|0EA5E9|Backend API / DB"
  "workstream::qa|EC4899|QA / Testing"
)

for spec in "${LABELS[@]}"; do
  IFS='|' read -r name color desc <<< "$spec"
  if [ "$PLATFORM" = "gitlab" ]; then
    glab label create --name "$name" --color "#$color" --description "$desc" 2>/dev/null || true
  else
    gh label create "$name" --color "$color" --description "$desc" --force
  fi
done
```

> `--force` (GitHub) and `|| true` (GitLab) make re-runs safe: existing labels are updated or skipped, never duplicated.

### 3.3 Configure Sprint Milestone

```bash
# GitLab — start + due date
glab api -X POST "projects/<GROUP>%2F<PROJECT>/milestones" \
  -f title="Sprint 1" -f start_date="2026-01-05" -f due_date="2026-01-16"

# GitHub — due date only (no start date); add an Iteration field if you need both
gh api -X POST "repos/<OWNER>/<REPO>/milestones" \
  -f title="Sprint 1" -f due_on="2026-01-16T18:00:00Z"
```

### 3.4 Configure the Board

| | GitLab CE | GitHub |
| :--- | :--- | :--- |
| **Board** | **Plan → Issue boards → New board**, one column per `workflow::*` label in order: ready → in-progress → in-review → qa-testing → blocked → done | **Projects → New project → Board**, set the **Status** field options to Backlog / Ready / In Progress / In Review / QA Testing / Blocked / Done, then add the repo |
| **Extra views** | Saved filter URLs (Milestone, Assignee, `workstream::*`) | Unlimited saved views (table / board / roadmap), filtered by milestone, label, assignee |

```bash
# GitHub: create the board from the CLI (then edit Status options in the UI)
gh project create --owner "<OWNER>" --title "Sprint Board"
gh project item-add <PROJECT_NUMBER> --owner "<OWNER>" --url "https://github.com/<OWNER>/<REPO>/issues/1"
```

Pick **one** source of truth for status per platform — GitLab: the `workflow::*` label; GitHub: the **Status** field. See [WORKFLOW_AND_BOARDS.md](WORKFLOW_AND_BOARDS.md#boards-per-platform).

### 3.5 Existing Project Onboarding (Skip Steps 4–5 if no Jira CSV)

1. Run Steps 2, 3.1–3.4.
2. Bulk-apply `workflow::backlog` (or `workflow::in-progress`) to existing open issues:
   ```bash
   # GitLab: Plan → Issues → Edit issues (bulk edit)
   # GitHub: multi-select issues in the list → Labels → workflow::backlog
   ```
3. Assign Sprint 1 issues to the `Sprint 1` milestone.

---

## Step 4: Export from Jira (If Migrating)

In Jira: **Filters → View all issues** → JQL:
- Recommended (Active + Backlog): `project = <KEY> AND statusCategory != Done ORDER BY created ASC`
- Full export: `project = <KEY> ORDER BY created ASC`
- Click **Export → Export Excel CSV (all fields)**.

---

## Step 5: Run Dry-Run & Import

Use [jira_csv_to_gitlab.py](jira_csv_to_gitlab.py) with `--platform gitlab` (default) or `--platform github`. Pass runtime team mappings via `--user-map` JSON.

```bash
# 1. Dry-run preview (no issues created) — GitLab
DRY_RUN=1 python3 jira_csv_to_gitlab.py \
  --platform gitlab --csv path/to/jira-export.csv --project <GROUP>/<PROJECT> \
  --default-assignee <LEAD_USERNAME> --user-map '{"Jira Name":"gitlab_user"}'

# 1. Dry-run preview — GitHub
DRY_RUN=1 python3 jira_csv_to_gitlab.py \
  --platform github --csv path/to/jira-export.csv --project <OWNER>/<REPO> \
  --default-assignee <LEAD_USERNAME> --user-map '{"Jira Name":"github_user"}'

# 2. Live import (idempotent: skips already-imported [KEY] titles) — swap DRY_RUN=0
```

> GitHub note: the importer creates any missing labels and milestones it needs before creating issues (GitHub silently drops unknown labels, GitLab rejects them). If a label/milestone can't be created, that ticket is skipped rather than imported half-labelled.

---

## Step 6: Post-Migration Verification

- [ ] Lead, Frontend, Backend, and QA members can access the project.
- [ ] Board shows the workflow stages with imported tickets in the matching column.
- [ ] Imported count matches:
  ```bash
  # GitLab
  glab issue list --milestone "Sprint 1" --all -P 50
  # GitHub
  gh issue list --milestone "Sprint 1" --state all --limit 200
  ```
- [ ] Spot-check 3 imported tickets: description, `type::*` / `priority::*` / `points::*` labels, assignee, milestone.
- [ ] Jira project set to **read-only / archived** so the team uses one source of truth.
