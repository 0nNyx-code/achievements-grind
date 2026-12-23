# GitHub Achievements — Rules, Tiers & Pitfalls

Community-verified reference (GitHub does not publish official criteria).
Last researched: 2026-12-23.

## Active achievements

| Achievement | How it's earned | Default | Bronze x2 | Silver x3 | Gold x4 |
|---|---|---|---|---|---|
| Pull Shark | PRs **you opened** get merged (own repos count) | 2 | 16 | 128 | 1024 |
| Starstruck | Stars on a repo **you own** (single repo) | 16 | 128 | 512 | 4096 |
| Pair Extraordinaire | Merged PRs containing a resolvable `Co-authored-by:` trailer | 1 | 10 | 24 | 48 |
| Galaxy Brain | Your Discussion answers **marked accepted by the question author** | 2 | 8 | 16 | 32 |
| Quickdraw | Close an issue/PR within 5 min of opening it | 1 | — | — | — |
| YOLO | Merge your own PR without a review | 1 | — | — | — |
| Public Sponsor | Sponsor someone via GitHub Sponsors (real money) | 1 | — | — | — |

## Not earnable

| Achievement | Status |
|---|---|
| Arctic Code Vault Contributor | Retired (2020 archive program) |
| Mars 2020 Helicopter Contributor | Retired |
| Heart On Your Sleeve | Disabled (experimental, rolled back) |
| Open Sourcerer | Disabled (experimental, rolled back) |
| Finishing Touch | GitHub-internal UI-quality PRs only |
| Proxima Pioneer / Staffshipper / Staffuser | GitHub staff only |

## Pitfalls that silently block progress

1. **Co-author emails must resolve to a real account.** `Co-authored-by:
   Someone <email>` only counts if that email is verified on a *different*
   GitHub account. Self-check: open the commit page — an avatar + hovercard
   on the co-author line means it counts; plain text means it doesn't.
   (Example: `583231+octocat@users.noreply.github.com` resolves to nothing —
   wrong user ID — so it never counts.)
2. **Squash merges can drop trailers.** The `Co-authored-by:` line must
   survive into the commit that lands on the default branch, not just exist
   inside the PR. Use merge commits when co-authorship matters, or verify the
   raw message of the landed commit.
3. **One count per PR** for Pair Extraordinaire — many co-authored commits in
   one merged PR still count as 1.
4. **Galaxy Brain cannot be self-awarded.** Marking your own answer on your
   own question does not count and has been observed to *block* the badge.
   The question author (or a repo maintainer with triage) must accept it.
5. **GitHub Community discussions don't count** since Feb 2024 (spam wave →
   achievements disabled there). Only repository Discussions count.
6. **Counters lag.** Staff have confirmed achievement updates can take days;
   don't panic right after a merge.
7. **Starstruck counts unique stars on one repo** — buying/exchanging stars
   is rank abuse; GitHub's 2024 fake-star purge deleted ~91% of flagged repos.

## Compliance note

GitHub's Acceptable Use Policies prohibit "automated excessive bulk activity",
"inauthentic interactions", and "rank abuse". Badge-farming scripts (bulk
empty PRs, bot stars, second accounts used as fake co-authors) have documented
account suspensions. Achievements on your own profile are a nice signal, but
the account itself (repos, projects, history) is the real asset — don't risk
it for badges.