#!/usr/bin/env python3
"""GitHub achievement progress tracker.

Queries the GitHub API and prints how close you are to each achievement tier.

Usage:
    export GITHUB_TOKEN=***   # or rely on `gh auth token`
    python3 check_progress.py [username]

Tiers are community-observed (GitHub does not publish official criteria):
  Pull Shark          2 / 16 / 128 / 1024   merged PRs you authored
  Starstruck          16 / 128 / 512 / 4096 stars on your best single repo
  Pair Extraordinaire 1 / 10 / 24 / 48      merged PRs containing a
                        Co-authored-by trailer that resolves to a GitHub account
  Galaxy Brain        2 / 8 / 16 / 32       answers marked accepted by OTHER
                        users in repo Discussions (no public API counter)
"""

import json
import os
import subprocess
import sys
import urllib.request

TIERS = {
    "Pull Shark": [2, 16, 128, 1024],
    "Starstruck": [16, 128, 512, 4096],
    "Pair Extraordinaire": [1, 10, 24, 48],
    "Galaxy Brain": [2, 8, 16, 32],
}


def gh_token() -> str:
    tok = os.environ.get("GITHUB_TOKEN")
    if tok:
        return tok
    try:
        return subprocess.run(
            ["gh", "auth", "token"], capture_output=True, text=True, check=True
        ).stdout.strip()
    except Exception:
        sys.exit("No token: set GITHUB_TOKEN or run `gh auth login`.")


def gql(token: str, query: str, variables: dict) -> dict:
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "achievement-progress-tracker",
        },
    )
    with urllib.request.urlopen(req) as r:
        return json.load(r)


def rest(token: str, path: str):
    req = urllib.request.Request(
        f"https://api.github.com{path}",
        headers={"Authorization": f"Bearer {token}", "User-Agent": "apt"},
    )
    with urllib.request.urlopen(req) as r:
        return json.load(r)


def tier_label(count: int, tiers: list) -> str:
    for i, t in enumerate(tiers):
        if count < t:
            names = ["default", "bronze", "silver", "gold"]
            if i == 0:
                return f"need {t - count} more for base badge"
            return f"need {t - count} more for {names[i]} (x{i + 1})"
    return "GOLD reached 🏆"


def main() -> None:
    token = gh_token()
    user = sys.argv[1] if len(sys.argv) > 1 else None
    if not user:
        me = gql(token, "{ viewer { login } }", {})
        user = me["data"]["viewer"]["login"]

    print(f"Progress for @{user}\n" + "=" * 46)

    # --- Pull Shark: merged PRs authored by the user ---
    # NOTE: the search query string must be passed as a variable; a $var
    # inside a string literal is NOT interpolated by GraphQL.
    q = """
    query($searchQuery: String!) {
      search(query: $searchQuery, type: ISSUE) {
        issueCount
      }
    }
    """
    merged = gql(token, q, {"searchQuery": f"is:pr is:merged author:{user}"})[
        "data"
    ]["search"]["issueCount"]
    print(f"Pull Shark          {merged:>5} merged PRs   -> {tier_label(merged, TIERS['Pull Shark'])}")

    # --- Starstruck: best single repo by stars ---
    repos = rest(token, f"/users/{user}/repos?per_page=100&type=owner&sort=updated")
    best = max(repos, key=lambda r: r["stargazers_count"], default=None)
    stars = best["stargazers_count"] if best else 0
    name = best["name"] if best else "-"
    print(f"Starstruck          {stars:>5} stars on {name:<12} -> {tier_label(stars, TIERS['Starstruck'])}")

    # --- Pair Extraordinaire: merged PRs whose commits carry a resolvable
    #     Co-authored-by trailer. Scan recent merged PRs' commits. ---
    q2 = """
    query($searchQuery: String!) {
      search(query: $searchQuery, type: ISSUE, first: 100) {
        nodes {
          ... on PullRequest {
            number
            repository { nameWithOwner }
            commits(last: 20) {
              nodes { commit { message } }
            }
          }
        }
      }
    }
    """
    prs = gql(token, q2, {"searchQuery": f"is:pr is:merged author:{user}"})[
        "data"
    ]["search"]["nodes"]
    coauth = 0
    for pr in prs:
        for c in pr["commits"]["nodes"]:
            msg = c["commit"]["message"]
            if any(
                line.lower().startswith("co-authored-by:")
                for line in msg.splitlines()
            ):
                coauth += 1
                break
    print(
        f"Pair Extraordinaire  {coauth:>5} co-authored merged PRs"
        f" (scan cap 100) -> {tier_label(coauth, TIERS['Pair Extraordinaire'])}"
    )

    print("Galaxy Brain        no public API counter — check your discussions manually.")
    print("\nNote: counters above are estimates; GitHub's internal counters can lag days.")


if __name__ == "__main__":
    main()