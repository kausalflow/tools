# Submission and review flow

```
visitor -> /submit/ form -> submit worker (workers/submit) -> GitHub issue labelled `submission`
        (or the GitHub issue form, prefilled)
        -> triage-issue.yml: scripts/triage/triage.py (checks, screenshot, relevance screen)
        -> PR "Add <tool>" (label ready, or draft + needs-info), with a preview link
           or: the issue is closed with the reason
        -> validate.yml (CI: entry schema + Hugo build), dispatched by publish.sh
        -> labelled auto-merge and CI passes: validate.yml merges it and starts pages.yml
           otherwise: maintainer reviews -> merge -> pages.yml publishes
```

## Auto-merge

The triage bot still opens a PR for every submission and CI still runs on it. A PR is merged without a
maintainer only when all of these hold:

- verdict `ready`, no problems or warnings in the report;
- the relevance screen says `yes` with `high` confidence and raised no flags;
- it is not an AI catalog entry with install commands (a person checks those);
- CI passes, and the PR is still exactly the bot's one commit adding one `content/tools/*.md` and its images.

Such PRs get the `auto-merge` label, and the report says why a PR was or was not marked. To undo one,
revert its merge commit. To stop auto-merging, remove the label from a PR, or drop the `auto-merge`
flag in `scripts/triage/publish.sh`.

**Backlog.** Run the "Re-screen open submission PRs" workflow (Actions tab) on PRs triaged before this
existed. It defaults to a dry run that only lists what it would do in the job summary; run it again with
`dry_run` off to label them: clear ones get `auto-merge` and CI, duplicates of an entry or of an older
open PR get `duplicate`, and the rest get `screened` and wait for you.

Setup: [anonymous-submissions.md](anonymous-submissions.md) (worker), [previews.md](previews.md) (PR previews),
[hosting-github-pages.md](hosting-github-pages.md) (site).

## What the triage step checks

| Check | Result when it fails |
| --- | --- |
| Name, summary (40+ characters) and http(s) link present | needs-info |
| Link loads (public hosts only, redirects re-checked) | needs-info |
| Same URL already listed, or already submitted in an open PR | reject (duplicate) |
| Same name, or another of its links already listed | warning (no auto-merge) |
| Similar slug already exists | warning, slug gets a suffix |
| Categories, fields and platforms map to `scripts/triage/taxonomy.yaml` | unknown values dropped, defaults used, noted in the report |
| MCP server, skill or plugin: type, "works with", source, install step | unknown AI apps dropped; no install step gives needs-info |
| Relevance screen by Claude (optional) | reject if clearly not a fit, warning if unsure; `yes` with high confidence allows auto-merge |

It also downloads the submitted image or takes a 1280x800 screenshot of the page.
Each PR body is the report, so the review is one page.

Pull requests that change `content/tools/` are validated by `validate.yml` against the same taxonomy, and the site is built.
New entries also fail CI when any of their links, their source or their name is already used by another entry
on the default branch (as it is when CI runs; play.google.com and youtube.com links keep their `?id=`).
The auto-merge step repeats that check right before merging, one merge at a time. Bot PRs show the result as the `validate (bot PR)` status.

## One-time setup

1. Repo **Settings > Actions > General**: allow GitHub Actions to create pull requests. Auto-merge also needs no branch rule on `master` that requires an approving review.
2. Optional repo secret `ANTHROPIC_API_KEY` (and variable `ANTHROPIC_WORKSPACE_ID` if the key is not workspace scoped) for the relevance screen. Without it the screen is skipped.
3. Worker and previews: see the two documents linked above.

## Running locally

```bash
pip install -r scripts/triage/requirements.txt
python scripts/triage/triage.py --csv submissions.csv --out triage-out --limit 5
python scripts/triage/validate_entries.py content/tools/some-tool.md
```

Each result is written to `triage-out/<id>/` as `verdict.json`, `report.md` and `tree/` (the files that would be committed).

## Changing the rules

- Allowed categories, fields, platforms, tags and synonyms: `scripts/triage/taxonomy.yaml`.
- Relevance criteria: `LLM_PROMPT` in `scripts/triage/triage.py`.
- Submissions are untrusted: text is only written through a YAML dumper and shown to the model as data.
