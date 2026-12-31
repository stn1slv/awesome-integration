#!/usr/bin/env python3
"""Reports GitHub repositories in README.md that moved or were archived long ago.

The report is written as Markdown to the output file. If there is nothing to
report, no file is created. Repositories archived less than ARCHIVED_YEARS ago
are left out on purpose.

Usage: GITHUB_TOKEN=... repo-health.py README.md report.md
"""
import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timezone

API_URL = os.environ.get("GITHUB_GRAPHQL_URL", "https://api.github.com/graphql")
ARCHIVED_YEARS = 5
BATCH_SIZE = 50
# The first path segments below belong to GitHub pages, not to repository owners.
NOT_OWNERS = {"apps", "features", "marketplace", "orgs", "sponsors", "topics"}


def listed_repositories(text):
    """Returns the unique owner/name pairs from the GitHub links, in list order."""
    found = {}
    for owner, name in re.findall(r"\]\(https?://github\.com/([\w-]+)/([\w.-]+)", text):
        if owner.lower() not in NOT_OWNERS:
            name = name.removesuffix(".git")
            found.setdefault(f"{owner}/{name}".lower(), f"{owner}/{name}")
    return list(found.values())


def fetch(repositories, token):
    """Returns the current data by listed name. A missing repository is None."""
    result = {}
    for start in range(0, len(repositories), BATCH_SIZE):
        batch = repositories[start:start + BATCH_SIZE]
        fields = []
        for index, repository in enumerate(batch):
            owner, name = repository.split("/")
            # GitHub follows renames here, so nameWithOwner is the current name.
            fields.append(
                f"r{index}: repository(owner: {json.dumps(owner)}, name: {json.dumps(name)}) "
                "{ nameWithOwner archivedAt }"
            )
        request = urllib.request.Request(
            API_URL,
            data=json.dumps({"query": "{ " + " ".join(fields) + " }"}).encode(),
            headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
        )
        with urllib.request.urlopen(request, timeout=60) as response:
            answer = json.load(response)
        errors = [e for e in answer.get("errors", []) if e.get("type") != "NOT_FOUND"]
        if errors or not answer.get("data"):
            sys.exit(f"GitHub API error: {errors or answer}")
        for index, repository in enumerate(batch):
            result[repository] = answer["data"][f"r{index}"]
    return result


def build_report(repositories, now):
    """Returns the Markdown report, or an empty string if there is nothing to report."""
    limit = now.replace(year=now.year - ARCHIVED_YEARS, day=min(now.day, 28))
    moved, archived = [], []
    for listed, data in repositories.items():
        if data is None:
            # The link check already reports links that do not work.
            print(f"Not found: {listed}")
            continue
        current = data["nameWithOwner"]
        if current.lower() != listed.lower():
            moved.append(f"- `{listed}` is now [{current}](https://github.com/{current})")
        if data["archivedAt"]:
            date = datetime.fromisoformat(data["archivedAt"].replace("Z", "+00:00"))
            if date <= limit:
                archived.append(f"- [{current}](https://github.com/{current}), archived on {date:%Y-%m-%d}")
    sections = []
    if moved:
        sections.append("### Moved or renamed\n\n" + "\n".join(moved))
    if archived:
        sections.append(f"### Archived more than {ARCHIVED_YEARS} years ago\n\n" + "\n".join(archived))
    return "\n\n".join(sections)


def main():
    readme, output = sys.argv[1:3]
    with open(readme, encoding="utf-8") as file:
        repositories = listed_repositories(file.read())
    if not repositories:
        sys.exit("No GitHub links found. Check the link format in the README.")
    print(f"Checking {len(repositories)} repositories.")
    report = build_report(fetch(repositories, os.environ["GITHUB_TOKEN"]), datetime.now(timezone.utc))
    if not report:
        print("Nothing to report.")
        return
    print(report)
    with open(output, "w", encoding="utf-8") as file:
        file.write(report + "\n")


if __name__ == "__main__":
    main()
