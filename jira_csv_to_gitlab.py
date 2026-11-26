#!/usr/bin/env python3
"""
jira_csv_to_gitlab.py — Universal Jira CSV -> GitLab CE / GitHub issue importer.

Uses `glab api` for GitLab and `gh api` for GitHub, so it reuses your existing CLI auth.

Usage:
  DRY_RUN=1 python3 jira_csv_to_gitlab.py --csv jira.csv --project group/repo
  DRY_RUN=0 python3 jira_csv_to_gitlab.py --csv jira.csv --project group/repo \
    --default-assignee lead_user --user-map '{"Jane Doe":"janedoe"}'
  DRY_RUN=0 python3 jira_csv_to_gitlab.py --platform github --csv jira.csv --project owner/repo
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


def gh_api(endpoint, method="GET", payload=None, paginate=False):
    """JSON-in / JSON-out wrapper so arrays and nested fields behave predictably."""
    cmd = ["gh", "api", "--paginate"] if paginate else ["gh", "api"]
    cmd += ["-X", method, endpoint]
    if payload is not None:
        cmd += ["--input", "-"]
    res = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        check=True,
        input=json.dumps(payload) if payload is not None else None,
    )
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
    parser = argparse.ArgumentParser(description="Import a Jira CSV export into GitLab CE or GitHub")
    parser.add_argument("--csv", required=True, help="Path to Jira CSV export")
    parser.add_argument("--project", required=True, help="group/repo (GitLab) or owner/repo (GitHub)")
    parser.add_argument("--platform", choices=["gitlab", "github"], default="gitlab")
    parser.add_argument("--user-map", default="{}", help="JSON map of Jira name/email -> platform username")
    parser.add_argument("--default-assignee", default=None, help="Fallback username")
    parser.add_argument("--include-done", action="store_true", help="Include Done/Closed Jira issues")
    args = parser.parse_args()

    dry_run = os.environ.get("DRY_RUN", "1") != "0"
    github = args.platform == "github"
    encoded_proj = urllib.parse.quote(args.project, safe="")
    user_map = json.loads(args.user_map)

    # Assignees are numeric IDs on GitLab and logins on GitHub.
    user_cache = {}
    for jira_u, handle in user_map.items():
        try:
            if github:
                user_cache[jira_u.lower()] = gh_api(f"users/{urllib.parse.quote(handle)}")["login"]
            else:
                data = glab_api(f"users?username={urllib.parse.quote(handle)}")
                if data:
                    user_cache[jira_u.lower()] = data[0]["id"]
        except subprocess.CalledProcessError:
            print(f"[WARN] User not found on {args.platform}: {handle}")

    default_assignee = None
    if args.default_assignee:
        try:
            if github:
                default_assignee = gh_api(
                    f"users/{urllib.parse.quote(args.default_assignee)}"
                )["login"]
            else:
                data = glab_api(f"users?username={urllib.parse.quote(args.default_assignee)}")
                if data:
                    default_assignee = data[0]["id"]
        except subprocess.CalledProcessError:
            print(f"[WARN] Default assignee not found on {args.platform}: {args.default_assignee}")

    if github:
        # GitHub milestones use `number`, GitLab uses `id`.
        milestones = {
            m["title"]: m["number"]
            for m in gh_api(
                f"repos/{args.project}/milestones?state=all&per_page=100", paginate=True
            )
        }
        existing_titles = {
            i["title"]
            for i in gh_api(f"repos/{args.project}/issues?state=all&per_page=100", paginate=True)
        }
        known_labels = {
            lbl["name"]
            for lbl in gh_api(f"repos/{args.project}/labels?per_page=100", paginate=True)
        }
    else:
        milestones = {
            m["title"]: m["id"]
            for m in glab_api(f"projects/{encoded_proj}/milestones?per_page=100")
        }
        existing_titles = {
            i["title"]
            for i in glab_api(f"projects/{encoded_proj}/issues?per_page=100&state=all")
        }
        known_labels = set()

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
            if github:
                m = gh_api(f"repos/{args.project}/milestones", method="POST", payload={"title": sprint_name})
                milestone_id = m["number"]
            else:
                m = glab_api(
                    f"projects/{encoded_proj}/milestones",
                    method="POST",
                    fields={"title": sprint_name},
                )
                milestone_id = m["id"]
            milestones[sprint_name] = milestone_id

        assignee_id = user_cache.get(get_first(row, {"assignee"}).lower(), default_assignee)
        final_title = f"[{key}] {title}" if key else title

        if final_title in existing_titles:
            print(f"[SKIP] Already exists: {final_title}")
            skipped += 1
            continue

        if dry_run:
            print(
                f"[DRY-RUN] {final_title} | labels={labels} | "
                f"sprint={sprint_name or '-'} | assignee={assignee_id}"
            )
        elif github:
            # GitHub silently drops unknown labels, so create them first.
            for lbl in labels:
                if lbl in known_labels:
                    continue
                try:
                    gh_api(
                        f"repos/{args.project}/labels",
                        method="POST",
                        payload={"name": lbl, "color": "ededed"},
                    )
                    known_labels.add(lbl)
                except subprocess.CalledProcessError as e:
                    if "already_exists" not in (e.stderr or ""):
                        raise
                    known_labels.add(lbl)

            payload = {"title": final_title, "body": full_desc, "labels": labels}
            if milestone_id:
                payload["milestone"] = milestone_id
            if assignee_id:
                payload["assignees"] = [assignee_id]
            gh_api(f"repos/{args.project}/issues", method="POST", payload=payload)
            existing_titles.add(final_title)
            created += 1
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
