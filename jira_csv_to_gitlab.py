#!/usr/bin/env python3
"""
jira_csv_to_gitlab.py — Universal Jira CSV -> GitLab CE issue importer via `glab api`.

Usage:
  DRY_RUN=1 python3 jira_csv_to_gitlab.py --csv jira.csv --project group/repo
  DRY_RUN=0 python3 jira_csv_to_gitlab.py --csv jira.csv --project group/repo \
    --default-assignee lead_user --user-map '{"Jane Doe":"janedoe"}'
"""
import argparse
import csv
import json
import os
import re
import subprocess
import urllib.parse

STATUS_MAP = {
    "backlog": "workflow::backlog",
    "new": "workflow::backlog",
    "to do": "workflow::ready",
    "selected for development": "workflow::ready",
    "in progress": "workflow::in-progress",
    "in review": "workflow::in-review",
    "code review": "workflow::in-review",
    "qa": "workflow::qa-testing",
    "testing": "workflow::qa-testing",
    "blocked": "workflow::blocked",
    "done": "workflow::done",
    "closed": "workflow::done",
    "resolved": "workflow::done",
}

TYPE_MAP = {
    "story": "type::story",
    "user story": "type::story",
    "new feature": "type::story",
    "feature": "type::story",
    "bug": "type::bug",
    "defect": "type::bug",
    "task": "type::task",
    "sub-task": "type::task",
    "spike": "type::spike",
}

PRIORITY_MAP = {
    "highest": "priority::P0-blocker",
    "blocker": "priority::P0-blocker",
    "high": "priority::P1-critical",
    "critical": "priority::P1-critical",
    "medium": "priority::P2-major",
    "low": "priority::P3-minor",
    "lowest": "priority::P3-minor",
}


def glab_api(endpoint, method="GET", fields=None):
    cmd = ["glab", "api", "-X", method, endpoint]
    for k, v in (fields or {}).items():
        cmd.extend(["-f", f"{k}={v}"])
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return json.loads(res.stdout) if res.stdout.strip() else {}


def nearest_points_label(raw):
    try:
        val = float(raw)
    except (TypeError, ValueError):
        return None
    buckets = [1, 2, 3, 5, 8]
    nearest = min(buckets, key=lambda b: abs(b - val))
    return f"points::{nearest}"


def main():
    parser = argparse.ArgumentParser(description="Import Jira CSV export into GitLab CE")
    parser.add_argument("--csv", required=True, help="Path to Jira CSV export")
    parser.add_argument("--project", required=True, help="GitLab project path (e.g. group/repo)")
    parser.add_argument("--user-map", default="{}", help="JSON map of Jira name/email -> GitLab username")
    parser.add_argument("--default-assignee", default=None, help="Fallback GitLab username")
    parser.add_argument("--include-done", action="store_true", help="Include Done/Closed Jira issues")
    args = parser.parse_args()

    dry_run = os.environ.get("DRY_RUN", "1") != "0"
    encoded_proj = urllib.parse.quote(args.project, safe="")
    user_map = json.loads(args.user_map)

    user_id_cache = {}
    for jira_u, gl_u in user_map.items():
        data = glab_api(f"users?username={urllib.parse.quote(gl_u)}")
        if data:
            user_id_cache[jira_u.lower()] = data[0]["id"]

    default_assignee_id = None
    if args.default_assignee:
        data = glab_api(f"users?username={urllib.parse.quote(args.default_assignee)}")
        if data:
            default_assignee_id = data[0]["id"]

    milestones = {
        m["title"]: m["id"]
        for m in glab_api(f"projects/{encoded_proj}/milestones?per_page=100")
    }
    existing_titles = {
        i["title"]
        for i in glab_api(f"projects/{encoded_proj}/issues?per_page=100&state=all")
    }

    with open(args.csv, newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        headers = next(reader)
        rows = list(reader)

    def get_first(row, candidates):
        for idx, h in enumerate(headers):
            if h.strip().lower() in candidates and idx < len(row) and row[idx].strip():
                return row[idx].strip()
        return ""

    def get_all(row, header_name):
        return [
            row[i].strip()
            for i, h in enumerate(headers)
            if h.strip().lower() == header_name and i < len(row) and row[i].strip()
        ]

    created = 0
    skipped = 0
    for row in rows:
        key = get_first(row, {"issue key", "key"})
        title = get_first(row, {"summary"})
        status_raw = get_first(row, {"status"}).lower()
        if not title:
            continue
        if not args.include_done and status_raw in {"done", "closed", "resolved"}:
            continue

        issue_type = TYPE_MAP.get(get_first(row, {"issue type", "type"}).lower(), "type::task")
        wf_label = STATUS_MAP.get(status_raw, "workflow::backlog")
        prio_label = PRIORITY_MAP.get(get_first(row, {"priority"}).lower(), "priority::P2-major")
        pts_label = nearest_points_label(
            get_first(row, {"custom field (story points)", "story points", "story point estimate"})
        )

        labels = [issue_type, wf_label, prio_label]
        if pts_label:
            labels.append(pts_label)

        epic_raw = get_first(row, {"custom field (epic link)", "epic link", "parent"})
        if epic_raw:
            slug = re.sub(r"[^a-z0-9-]+", "-", epic_raw.lower()).strip("-")
            if slug:
                labels.append(f"epic::{slug}")

        desc = get_first(row, {"description"})
        comments = get_all(row, "comment")
        full_desc = f"**Migrated from Jira:** `{key}`\n\n{desc}" if key else desc
        if comments:
            full_desc += "\n\n---\n### Migrated Comments\n" + "\n\n".join(f"- {c}" for c in comments)

        sprints = get_all(row, "sprint")
        sprint_name = sprints[-1] if sprints else ""
        milestone_id = milestones.get(sprint_name)
        if sprint_name and not milestone_id and not dry_run:
            m = glab_api(
                f"projects/{encoded_proj}/milestones",
                method="POST",
                fields={"title": sprint_name},
            )
            milestone_id = m["id"]
            milestones[sprint_name] = milestone_id

        assignee_raw = get_first(row, {"assignee"}).lower()
        assignee_id = user_id_cache.get(assignee_raw, default_assignee_id)
        final_title = f"[{key}] {title}" if key else title

        if final_title in existing_titles:
            print(f"[SKIP] Already exists: {final_title}")
            skipped += 1
            continue

        if dry_run:
            print(
                f"[DRY-RUN] {final_title} | labels={labels} | "
                f"sprint={sprint_name or '-'} | assignee_id={assignee_id}"
            )
        else:
            fields = {
                "title": final_title,
                "description": full_desc,
                "labels": ",".join(labels),
            }
            if milestone_id:
                fields["milestone_id"] = milestone_id
            if assignee_id:
                fields["assignee_ids[]"] = assignee_id
            glab_api(f"projects/{encoded_proj}/issues", method="POST", fields=fields)
            existing_titles.add(final_title)
            created += 1

    if dry_run:
        print(f"Dry-run complete. Skipped={skipped}.")
    else:
        print(f"Import complete. Created={created}, Skipped={skipped}.")


if __name__ == "__main__":
    main()
