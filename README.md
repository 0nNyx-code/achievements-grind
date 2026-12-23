# achievements-grind

Tracking tools for GitHub profile achievements.

- `check_progress.py` — query the GitHub API and see how close you are to
  each achievement tier (Pull Shark, Starstruck, Pair Extraordinaire, …).
- `ACHIEVEMENTS.md` — community-verified rules, tier thresholds and the
  pitfalls that silently block progress (unresolvable co-author emails,
  squash-merge trailer loss, self-accepted answers, …).
- `.github/workflows/progress.yml` — runs the tracker on push and weekly,
  uploading a progress report as an artifact.

## Usage

```bash
export GITHUB_TOKEN=***   # or `gh auth login`
python3 check_progress.py [username]
```