# Jira to GitLab Cheat Sheet (Click-by-Click for Jira Users)

If you know Jira and are using GitLab for the first time, use this table to find **exactly where to click** and **how to do it** in GitLab.

---

## Side-by-Side Translation: "In Jira I do X -> In GitLab I do Y"

| What you did in Jira | What it is called in GitLab | Exactly where to click & how to do it |
| :--- | :--- | :--- |
| **Create an Epic** | **`epic::*` Label + Tracking Issue** | 1. Go to **Manage -> Labels -> New label**, create e.g. `epic::checkout` (one time).<br>2. *(Optional)* Create 1 Issue titled `Epic: Checkout` and list child issues (`- [ ] #12`, `- [ ] #13`) in the description to see a progress bar (`2 of 5 tasks completed`).<br>3. Tag every related ticket with the `epic::checkout` label. |
| **View all tickets in an Epic** | **Filter Issues by `epic::*`** | Go to **Plan -> Issues** -> click the search bar -> select **Label = `epic::checkout`**. |
| **Create a Sprint** | **Milestone** | Go to **Plan -> Milestones -> New milestone** -> Name it `Sprint 1` -> set **Start date** and **Due date** (2 weeks). |
| **Create a Story / Bug / Task** | **Issue + Template** | Go to **Plan -> Issues -> New issue** -> click **Choose a template** (`Feature`, `Bug`, `Task`, or `Spike`) -> fill in the sections -> **Create issue**. |
| **Create Sub-tasks** | **Tasks (Child items)** | Open an Issue -> scroll to **Child items** -> click **Add -> New task** (or type `- [ ] Subtask` in the description). |
| **Set Story Points** | **`points::*` Label** | Open the Issue -> right sidebar **Labels -> Edit** -> pick `points::1`, `points::2`, `points::3`, `points::5`, or `points::8`. |
| **Set Priority** | **`priority::*` Label** | Right sidebar **Labels -> Edit** -> pick `priority::P0-blocker`, `P1-critical`, `P2-major`, or `P3-minor`. |
| **Change Status** (To Do / In Progress / QA / Done) | **Drag card on Issue Board** | Go to **Plan -> Issue boards** -> **drag the ticket card** from one column to the next (`workflow::ready` -> `workflow::in-progress` -> `workflow::in-review` -> `workflow::qa-testing` -> `workflow::done`). |
| **Assign to a Sprint** | **Set Milestone** | Open the Issue -> right sidebar **Milestone -> Edit** -> select `Sprint 1`. |
| **Log Time** | **`/estimate` and `/spend`** | In any Issue comment box, type `/estimate 4h` or `/spend 2h` and click **Comment**. |
| **Watch a Ticket** | **Notifications toggle** | Open the Issue -> right sidebar -> toggle **Notifications** ON (or `@mention` someone in a comment). |
| **Link Code / PR** | **Create Merge Request button** | Inside an Issue, click **Create merge request** (auto-creates branch + links MR). Writing `Closes #12` in the MR description auto-closes the ticket on merge. |

---

## Common Confusions (Read This First!)

1. **"Where is the Save button?"**
   In GitLab's right sidebar (Assignee, Milestone, Labels), changes save **instantly** as soon as you click out of the dropdown.
2. **"Why are there no Epics in the left menu?"**
   Epics are a paid GitLab Premium feature. We use `epic::<name>` labels + an optional Tracking Issue checklist — it gives the exact same grouping and progress bar for free.
3. **"How do I change ticket status without breaking labels?"**
   Always **drag the card on the Issue Board** (**Plan -> Issue boards**). Dragging automatically removes the old `workflow::*` label and adds the new one.
4. **"Can I paste screenshots directly?"**
   Yes! Copy any screenshot (Cmd+Shift+4 / Snipping Tool) and **Ctrl+V / Cmd+V** directly into any Issue description or comment box. GitLab uploads it automatically.
