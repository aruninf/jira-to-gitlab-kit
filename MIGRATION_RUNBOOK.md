# Jira to GitLab CE — Agent & Team Migration Runbook

> **Universal Runbook:** Designed for **any project** (new repo, existing GitLab repo, or Jira CSV migration).

---

## Agent Execution Protocol (Ask First, Then Execute)

When an AI Agent executes this runbook, **collect all runtime inputs from the user before running any write commands** against GitLab:

1. **Target GitLab Project**
   - GitLab host URL (e.g. `https://gitlab.example.com`)
   - Mode: **New project** | **Existing GitLab project** | **Jira CSV migration**
   - Group & Project name/slug (e.g. `my-group/my-app`)
2. **Team Roster & Roles (Required)**
   Ask who fills each role, their GitLab `@username`, and (if migrating from Jira) their Jira display name or email:
   - **Tech Lead / PM** -> Access Level `40` (Maintainer)
   - **Frontend / Mobile Engineer(s)** -> Access Level `30` (Developer)
   - **Backend Engineer(s)** -> Access Level `30` (Developer)
   - **QA Engineer(s)** -> Access Level `30` (Developer) or `20` (Reporter)
   - **Optional:** Design / DevOps + fallback assignee if a Jira ticket has no matching user
3. **Migration Scope (Only if Jira CSV provided)**
   - Path to Jira CSV export (e.g. `jira-export.csv`)
   - Scope: **Active + Backlog only** (`status != Done/Closed`, recommended) or **All tickets**
   - Confirm **Dry-Run first** (`DRY_RUN=1`) before creating issues

---

## Step 1: Verify GitLab CLI & Project

```bash
# 1. Verify glab authentication
glab auth status

# 2. Check target project (URL-encode group/project as group%2Fproject)
glab api "projects/<GROUP>%2F<PROJECT>"
```

If creating a **new project**:
```bash
glab repo create <GROUP>/<PROJECT> --private
```

---

## Step 2: Add Team Members to Project

```bash
# Lookup user ID
glab api "users?username=<USERNAME>"

# Add member (access_level: 20=Reporter, 30=Developer, 40=Maintainer)
glab api -X POST "projects/<GROUP>%2F<PROJECT>/members" \
  -f user_id=<USER_ID> \
  -f access_level=30
```

> If a user already inherits access from the parent GitLab Group, `409 Conflict` is expected and safe to ignore.

---

## Step 3: Bootstrap Templates, Labels, Milestone & Board

### 3.1 Issue & MR Templates
Ensure `.gitlab/issue_templates/` (`Feature.md`, `Bug.md`, `Task.md`, `Spike.md`) and `.gitlab/merge_request_templates/` are committed on `main`. Use `/label ~"points::3"` (not `/weight`, which is Premium-only).

### 3.2 Create Standard Labels (Idempotent)

```bash
# Workflow columns (Board order)
glab label create --name "workflow::backlog"     --color "#6B7280" --description "Unprioritized / grooming" || true
glab label create --name "workflow::ready"       --color "#3B82F6" --description "Sprint ready (DoR met)" || true
glab label create --name "workflow::in-progress" --color "#F59E0B" --description "Active engineering" || true
glab label create --name "workflow::in-review"   --color "#8B5CF6" --description "MR under review" || true
glab label create --name "workflow::qa-testing"  --color "#EC4899" --description "QA verification" || true
glab label create --name "workflow::blocked"     --color "#EF4444" --description "Blocked on dependency" || true
glab label create --name "workflow::done"        --color "#10B981" --description "Merged & verified" || true

# Issue types
glab label create --name "type::story" --color "#6366F1" --description "User story" || true
glab label create --name "type::bug"   --color "#DC2626" --description "Defect / regression" || true
glab label create --name "type::task"  --color "#64748B" --description "Engineering task" || true
glab label create --name "type::spike" --color "#0EA5E9" --description "Timeboxed R&D" || true

# Priority
glab label create --name "priority::P0-blocker"  --color "#991B1B" --description "Drop everything" || true
glab label create --name "priority::P1-critical" --color "#EF4444" --description "Sprint critical" || true
glab label create --name "priority::P2-major"    --color "#F59E0B" --description "Standard priority" || true
glab label create --name "priority::P3-minor"    --color "#94A3B8" --description "Low priority" || true

# Story points (CE replacement for /weight)
glab label create --name "points::1" --color "#E0F2FE" --description "Story Points: 1 (< 2h)" || true
glab label create --name "points::2" --color "#BAE6FD" --description "Story Points: 2 (Half day)" || true
glab label create --name "points::3" --color "#7DD3FC" --description "Story Points: 3 (1-2 days)" || true
glab label create --name "points::5" --color "#38BDF8" --description "Story Points: 5 (3-4 days)" || true
glab label create --name "points::8" --color "#0284C7" --description "Story Points: 8 (Full sprint)" || true

# Workstreams (Team filtering)
glab label create --name "workstream::frontend" --color "#8B5CF6" --description "Frontend / Mobile UI" || true
glab label create --name "workstream::backend"  --color "#0EA5E9" --description "Backend API / DB" || true
glab label create --name "workstream::qa"       --color "#EC4899" --description "QA / Testing" || true
```

### 3.3 Configure Milestone & Issue Board
1. Create **Sprint 1** under **Plan -> Milestones -> New milestone** (2-week Start & Due Date).
2. Open **Plan -> Issue boards** and add columns in sequence:
   `workflow::ready` -> `workflow::in-progress` -> `workflow::in-review` -> `workflow::qa-testing` -> `workflow::blocked` -> `workflow::done`.

### 3.4 Existing GitLab Project Onboarding (Skip Steps 4–5 if No Jira CSV)
1. Run Steps 2 and 3.1–3.3 above.
2. Open **Plan -> Issues**, use **Edit issues** (bulk edit) to apply `workflow::backlog` (or `workflow::in-progress`) to existing open issues.
3. Assign Sprint 1 issues to the `Sprint 1` Milestone.

---

## Step 4: Export from Jira (If Migrating)

In Jira: **Filters -> View all issues** -> JQL:
- Recommended (Active + Backlog): `project = <KEY> AND statusCategory != Done ORDER BY created ASC`
- Full export: `project = <KEY> ORDER BY created ASC`
- Click **Export -> Export Excel CSV (all fields)**.

---

## Step 5: Run Dry-Run & Import

Use [jira_csv_to_gitlab.py](jira_csv_to_gitlab.py) in this folder. Pass runtime team mappings via `--user-map` JSON or edit `USER_MAP` in the script:

```bash
# 1. Dry-run preview (no issues created)
DRY_RUN=1 python3 docs/jira_to_gitlab/jira_csv_to_gitlab.py \
  --csv path/to/jira-export.csv \
  --project <GROUP>/<PROJECT> \
  --default-assignee <LEAD_USERNAME> \
  --user-map '{"Jira Name":"gitlab_user"}'

# 2. Execute live import (idempotent: skips already-imported [KEY] titles)
DRY_RUN=0 python3 docs/jira_to_gitlab/jira_csv_to_gitlab.py \
  --csv path/to/jira-export.csv \
  --project <GROUP>/<PROJECT> \
  --default-assignee <LEAD_USERNAME> \
  --user-map '{"Jira Name":"gitlab_user"}'
```

---

## Step 6: Post-Migration Verification

- [ ] Lead, Frontend, Backend, and QA members have access to the GitLab project.
- [ ] Issue Board shows `workflow::*` columns with imported tickets in their matching stage.
- [ ] `glab issue list --milestone "Sprint 1" --all -P 50` matches expected Sprint 1 ticket count.
- [ ] Jira project is set to **read-only / archived** so the team uses GitLab as the single source of truth.
