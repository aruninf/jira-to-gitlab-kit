# Daily Role Guides: QA, Developers & PM/Lead

Simple, 2-minute daily workflows for team members switching from Jira to GitLab.

---

## 1. For QA Engineers (Zero Coding Knowledge Needed)

### Where do I find tickets ready for testing?
1. Open the project in GitLab -> left menu: **Plan -> Issue boards**.
2. *(Optional)* Filter by **Milestone = `Sprint 1`** in the top search bar.
3. Look at the **`workflow::qa-testing`** column — every card here is ready for QA.

### How do I PASS a ticket?
1. Open the ticket, leave a quick comment (e.g. `Verified on iOS & Android staging build. Passed.`).
2. Drag the card from `workflow::qa-testing` to **`workflow::done`** (and click **Close issue** inside the ticket if it's still open).

### How do I FAIL a ticket (send back to Developer)?
1. Open the ticket and comment with:
   - What failed + steps to reproduce
   - Screenshot / screen recording (just paste directly into the comment box)
   - `@mention` the developer (e.g. `@dev_username please check`)
2. On **Plan -> Issue boards**, drag the card back to **`workflow::in-progress`** (or **`workflow::blocked`** if it's a blocker).

### How do I log a NEW Bug?
1. Left menu: **Plan -> Issues -> New issue**.
2. In the **Template** dropdown, select **`Bug`**.
3. Fill in:
   - **Title:** `fix: [Short bug summary]`
   - **Steps to Reproduce** + **Expected vs Actual**
   - Paste screenshot/logs directly into the description.
4. Right sidebar:
   - **Assignee:** pick the Developer (or leave unassigned for Lead triage)
   - **Milestone:** pick the current Sprint (if it must be fixed this sprint)
   - **Labels:** keep `type::bug`, set `priority::P1-critical` (or `P2-major`), and `workflow::ready` (or `workflow::backlog`).
5. Click **Create issue**.

---

## 2. For Developers (Frontend, Mobile, Backend)

### Daily Flow
1. **Pick work:** Go to **Plan -> Issue boards**, pick a ticket from **`workflow::ready`**, assign yourself, and drag it to **`workflow::in-progress`**.
2. **Start coding:** Open the ticket and click **Create merge request** (creates a linked branch + draft MR automatically).
3. **Code review:** When ready, mark MR as Ready, ensure `Closes #<issue_number>` is in the MR description, and drag the ticket to **`workflow::in-review`**.
4. **Handoff to QA:** Once merged to the test/staging branch, drag the ticket to **`workflow::qa-testing`** and `@mention` QA with build/test notes.
5. **Blocked?** Drag to **`workflow::blocked`**, add a comment explaining why, and `@mention` the person/owner who can unblock it.

---

## 3. For PM / Tech Lead

### Weekly / Sprint Flow
1. **Backlog Grooming:**
   - Open **Plan -> Issues** filtered by `workflow::backlog`.
   - Ensure every ready ticket has Acceptance Criteria, `type::*`, `priority::*`, and `points::*` (`1/2/3/5/8`).
   - Move groomed tickets to `workflow::ready`.
2. **Sprint Planning:**
   - Create **Plan -> Milestones -> New milestone** (`Sprint X`, 2-week dates).
   - Filter Board by `workflow::ready`, assign tickets to the Milestone and team members.
3. **Daily Standup (15 min):**
   - Share screen on **Plan -> Issue boards** (filtered by current Milestone).
   - Walk right-to-left: `workflow::blocked` -> `workflow::qa-testing` -> `workflow::in-review` -> `workflow::in-progress`.
4. **Sprint Status Check:**
   - Open **Plan -> Milestones -> Sprint X** to see `% complete`, open vs closed count, and remaining tickets.
