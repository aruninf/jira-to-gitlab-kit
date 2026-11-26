# Daily Role Guides: QA, Developers & PM/Lead (GitLab CE & GitHub)

Simple, 2-minute daily workflows for team members switching from Jira. Each step shows the **GitLab** path first and the **GitHub** path under it — use the platform your project lives on.

---

## 1. For QA Engineers (Zero Coding Knowledge Needed)

### Where do I find tickets ready for testing?
1. Open the project board:
   - **GitLab:** **Plan → Issue boards**
   - **GitHub:** **Projects → your board view** (or **Issues** → search `is:open label:"workflow::qa-testing"`)
2. *(Optional)* Filter to the current sprint — **Milestone = `Sprint 1`** on both.
3. Every card in the **`workflow::qa-testing`** column (GitHub: **Status = QA Testing**) is ready for QA.

### How do I PASS a ticket?
1. Open the ticket, comment (`Verified on iOS & Android staging build. Passed.`).
2. Move it:
   - **GitLab:** drag `workflow::qa-testing` → **`workflow::done`**, then **Close issue** if still open.
   - **GitHub:** drag the card to the **Done** column (that sets Status), then **Close issue**.

### How do I FAIL a ticket (send back to Developer)?
1. Comment with:
   - What failed + steps to reproduce
   - Screenshot / screen recording (paste straight into the comment box)
   - `@mention` the developer
2. Drag the card back:
   - **GitLab:** → **`workflow::in-progress`** (or `workflow::blocked` if it's a blocker)
   - **GitHub:** → **In Progress** column (or **Blocked**)

### How do I log a NEW Bug?
1. **GitLab:** **Plan → Issues → New issue** · **GitHub:** **Issues → New issue**
2. Pick the **`Bug`** template.
3. Fill in:
   - **Title:** `fix: [Short bug summary]`
   - **Steps to Reproduce** + **Expected vs Actual**
   - Paste screenshot/logs into the description.
4. Right sidebar:
   - **Assignee** (GitLab: also **Assignees**) → the Developer, or leave empty for Lead triage
   - **Milestone** → current Sprint (if it must be fixed this sprint)
   - **Labels** → `type::bug`, `priority::P1-critical` (or `P2-major`), `workflow::ready` (or `workflow::backlog`)
5. **Create issue**.

---

## 2. For Developers (Frontend, Mobile, Backend)

### Daily Flow
1. **Pick work:** board → take a ticket from **`workflow::ready`** → assign yourself → drag to **in-progress**.
2. **Start coding:**
   - **GitLab:** open the ticket → **Create merge request** (branch + draft MR auto-created).
   - **GitHub:** open the ticket → **Development → Create a branch** → push → **Compare & pull request**.
3. **Code review:** mark the MR/PR ready, keep `Closes #<issue_number>` in the description, drag the ticket to **in-review**.
4. **Handoff to QA:** once merged to the test/staging branch, drag to **qa-testing** and `@mention` QA with build notes.
5. **Blocked?** Drag to **blocked**, comment why, `@mention` whoever can unblock it.

### Small platform differences
| Task | GitLab CE | GitHub |
| :--- | :--- | :--- |
| Draft MR/PR | MR → **Mark as ready** | PR → **Ready for review** |
| Approve | **Approve** button | **Review → Approve** |
| Merge strategy | project setting | repo setting (squash recommended to keep `Closes` clean) |
| Delete branch on merge | setting | setting |

---

## 3. For PM / Tech Lead

### Weekly / Sprint Flow
1. **Backlog Grooming:**
   - **GitLab:** **Plan → Issues** filtered by `workflow::backlog` · **GitHub:** **Issues** → `is:open label:"workflow::backlog"`
   - Ensure every ready ticket has Acceptance Criteria, `type::*`, `priority::*`, `points::*` (`1/2/3/5/8`).
   - Move groomed tickets to `workflow::ready`.
2. **Sprint Planning:**
   - **GitLab:** **Plan → Milestones → New milestone** (`Sprint X`, start + due date) · **GitHub:** **Issues → Milestones → New milestone** (due date only; use a Projects Iteration field if you need a start date).
   - Filter the board by `workflow::ready`, assign the Milestone and owners.
3. **Daily Standup (15 min):** share the board filtered by the current Milestone; walk right-to-left: `blocked` → `qa-testing` → `in-review` → `in-progress`.
4. **Sprint Status:**
   - **GitLab:** **Plan → Milestones → Sprint X** (`%` complete, open vs closed).
   - **GitHub:** **Issues → Milestones → Sprint X**, or a Projects **Insights** chart for points burn.
5. **Access management:**
   - **GitLab:** **Manage → Members** — Maintainer `40`, Developer `30`, Reporter `20`.
   - **GitHub:** **Settings → Collaborators and teams** — Admin, Write, Read (or Triage for QA-only).
