# Jira → GitLab / GitHub Cheat Sheet (Click-by-Click for Jira Users)

If you know Jira and are new to GitLab **or** GitHub, use this table to find **exactly where to click**. Both columns assume the labels, templates, and board from this kit are already installed.

---

## Side-by-Side Translation: "In Jira I do X → here is where it lives"

| What you did in Jira | In GitLab CE | In GitHub |
| :--- | :--- | :--- |
| **Create an Epic** | **`epic::*` label + Tracking Issue.** **Manage → Labels → New label** → `epic::checkout`. *(Optional)* create an issue `Epic: Checkout` and list children (`- [ ] #12`, `- [ ] #13`) to get a progress bar. | **`epic::*` label + Tracking Issue.** **Issues → Labels → New label** → `epic::checkout`. The same `- [ ] #12` checklist renders a progress bar. *(Optional)* add it to a Projects **Roadmap** view for a timeline. |
| **View all tickets in an Epic** | **Plan → Issues** → search bar → **Label = `epic::checkout`**. | **Issues** → search box → `is:issue label:"epic::checkout"`. |
| **Create a Sprint** | **Plan → Milestones → New milestone** → `Sprint 1` → set **Start date** + **Due date** (2 weeks). | **Issues → Milestones → New milestone** → `Sprint 1` → **Due date** only (GitHub has no start date). For real 2-week boxes use a Projects **Iteration** field instead. |
| **Create a Story / Bug / Task / Spike** | **Plan → Issues → New issue** → **Choose a template** (`Feature`, `Bug`, `Task`, `Spike`) → fill → **Create issue**. | **Issues → New issue** → pick the template (`Get started`) → fill → **Create**. |
| **Create Sub-tasks** | Open the issue → **Child items → Add → New task**. | Open the issue → **Add sub-issue** (GitHub sub-issues), or type `- [ ] Subtask` in the description. |
| **Set Story Points** | Right sidebar **Labels → Edit** → `points::1`, `2`, `3`, `5`, or `8`. | Same labels, **or** a Projects **number** field named `Story Points` (nicer totals, but labels travel with the issue). |
| **Set Priority** | Right sidebar **Labels → Edit** → `priority::P0-blocker` … `P3-minor`. | Same: right sidebar **Labels → Edit**. |
| **Change Status** (To Do / In Progress / QA / Done) | **Plan → Issue boards** → **drag the card** between columns. Dragging swaps the `workflow::*` label for you. | **Projects → your board view** → **drag the card** between **Status** columns. Dragging sets the Status field (not the label) — pick one as the source of truth, see [WORKFLOW_AND_BOARDS.md](WORKFLOW_AND_BOARDS.md#boards-per-platform). |
| **Assign to a Sprint** | Right sidebar **Milestone → Edit** → `Sprint 1`. | Right sidebar **Milestone → Edit** (or set the **Iteration** field in Projects). |
| **Log Time** | Comment box → `/estimate 4h` or `/spend 2h` → **Comment**. | **Not native.** Comment `estimate: 4h` / `spend: 2h` so it's searchable, or keep a Projects number field `Hours`. |
| **Watch a Ticket** | Right sidebar → **Notifications** ON. | Right sidebar → **Subscribe**. |
| **Link Code / PR** | Inside the issue → **Create merge request** (branch + MR auto-linked). `Closes #12` auto-closes on merge. | Inside the issue → **Development → Create a branch** → push → **Compare & pull request**. `Closes #12` auto-closes on merge. |

---

## Common Confusions (Read This First!)

1. **"Where is the Save button?"**
   Both platforms save sidebar edits (Assignee, Milestone, Labels) **instantly** when you click out of the dropdown.
2. **"Why are there no Epics in the left menu?"**
   GitLab: Epics are Premium. GitHub: epics don't exist at all. Either way we use `epic::<name>` labels + an optional Tracking Issue checklist — same grouping, same progress bar, free.
3. **"How do I change status without breaking labels?"**
   GitLab: **drag the card on the Issue Board** — it removes the old `workflow::*` label and adds the new one.
   GitHub: **drag the card on the Projects board** — that sets the **Status** field; labels stay as filters. Don't maintain both by hand.
4. **"Can I paste screenshots directly?"**
   Yes on both — copy a screenshot (Cmd+Shift+4 / Snipping Tool) and **Ctrl+V / Cmd+V** into any issue, comment, or PR body. Uploads automatically.
5. **"Where are my sprint burndowns?"**
   GitLab CE: no native burndown (Premium). GitHub: Projects **Insights → charts** can chart points over time — close enough, free.
