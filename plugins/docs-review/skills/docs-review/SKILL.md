---
name: docs-review
description: Use when the user wants a review of documentation across the Climate team (Chap and GeoService groups) repos (chap-core, chap-site, chap-frontend, chapkit, SDKs, model examples, open-geo-service, climate-tools, climate-app, climate-sre) to find holes. Checks docs against code, overlap and contradictions between sources, reader journeys, and structure and links, and produces a shareable HTML report. Triggers on "review the docs", "docs review", "find holes in the documentation", "check our documentation", "are the docs up to date".
---

# Docs review

Find holes in the documentation: what is wrong compared to the code, what is
duplicated or contradicts across sources, where a reader gets stuck, and what is
broken or unreachable. The run is read-only and ends in a report; nothing is edited,
and no issues or PRs are created.

The sources live in `sources.md` next to this file. The reader journeys are the user
stories in [dhis2-chap/user-stories](https://github.com/dhis2-chap/user-stories);
the review also checks that those stories still make sense against the docs, and
that they agree with the user stories open-geo-service keeps in its own
documentation. The team's terminology, its principles (what the team believes and
has decided) and earlier documentation reviews come from the knowledge base
[dhis2-chap/chap-first-brain](https://github.com/dhis2-chap/chap-first-brain),
which replaced chap-infobase (see "Background" in `sources.md`); the review reports
docs that contradict a principle, and principles that look wrong next to the docs or
code. At the end, the
review lists repos in the orgs that `sources.md` does not cover yet, so the list of
sources keeps up with new repos.
Scripts are in `scripts/`, the reviewer briefs and the findings format in
`reference/`.

## Works in any agent

The workflow runs in Claude Code, Codex, Copilot or any agent that can run shell
commands and read files. Three steps use a feature not every agent has, and each
has a fallback:

| Step | With the feature | Without it |
|------|------------------|------------|
| 0. Ask | A question tool (Claude Code: `AskUserQuestion`) | Ask the same questions in one plain message and wait for the answer |
| 2. Review | Subagents, launched in parallel | Follow each brief yourself, one after the other |
| 3. Report | An Artifact tool that publishes HTML (Claude Code) | Hand over the HTML file path |

Decide once at the start which case you are in; do not try a tool you do not have.

## Requirements

- `gh` authenticated with read access to the `dhis2` and `dhis2-chap` orgs.
  chap-first-brain is private; without access to it the review runs without the
  terminology and principles checks and the earlier reviews.
- `python3`, and `uv` (for `pick.py` and `structure.py`, which need PyYAML).
- A work directory: the agent's scratch or temp directory if it has one, else
  `mktemp -d`. Called `WORKDIR` below. `SKILL_DIR` is the directory of this file.

## 0. Ask

Read `sources.md`. Unless the user already said, ask once, in one question-tool call
or one plain message:

1. **Teams** (single select): Modeling platform, Climate data, or Both. Shared sources
   (`climate-sre`) are included with either.
2. **Scope** (single select): everything in the selected teams (default), pick
   groups, or name repos.
3. **Checks** (multi-select, all on by default): Docs vs code, Overlap between
   sources, Reader journeys (including whether the user stories still make sense),
   Structure and links.

If the user chose to pick groups, ask once more with the groups of the selected
teams as a multi-select (from `sources.md`: modeling has `core`, `chapkit`, `sdk`,
`examples`; climate has `geoservice`, `climate-tools`, `climate-app`; shared has `sre`). If
they chose to name repos, take the names as free text.

## 1. Select, fetch, mechanical checks

```
cd WORKDIR
cp SKILL_DIR/scripts/*.py .
git -c credential.helper='!gh auth git-credential' clone -q --depth 1 https://github.com/dhis2-chap/user-stories.git stories
git -c credential.helper='!gh auth git-credential' clone -q --depth 1 https://github.com/dhis2-chap/chap-first-brain.git brain
uv run --with pyyaml python pick.py SKILL_DIR/sources.md --stories stories --teams modeling,climate [--groups ...] [--repos ...] --checks code,overlap,journey,structure
python3 fetch.py
uv run --with pyyaml python structure.py
python3 coverage.py SKILL_DIR/sources.md
```

Skip the user-stories clone and `--stories` when the journey check is not selected,
and the chap-first-brain clone when neither overlap nor journey is. If the
chap-first-brain clone fails, continue without it and say so in the reply. Its
`Archive/` is in DVC and is not needed.
Only stories that are current and primary are journeys. If `pick.py` warns that there are
no journeys, say so in the reply and continue with the other checks.
If `pick.py` warns that such stories start in a repo or at a url that is not in Sources, those
readers are not reviewed in any run: say so in the reply, with the story ids, and in
step 4 propose a fix (the story's `starts_at` repo is out of date, or the repo should
be added to Sources).
`fetch.py` clones every selected repo shallow over HTTPS in parallel (seconds, not
minutes) and lists the repos in each org. If a clone fails, report it and continue
without that repo. Run `structure.py` even when the structure check is not selected:
its output keeps the other reviewers from reporting broken links. Delete
`findings_structure.json` before the report if structure was not selected.
`coverage.py` lists the repos that are neither in Sources nor in Not reviewed,
whatever teams were selected; it does not feed the reviewers.

## 2. Review

The review is a set of independent jobs, each described by a brief in `reference/`.
Fill `{workdir}`, `{skill_dir}`, `{today}` and `{checks}` in the briefs and write
them to `WORKDIR`. The jobs are:

- **Source reviewers** (if `code` or `structure` is selected): one per group in
  `config.json`, from `reference/subagent-source.md`.
- **Overlap reviewers** (if `overlap`): one per selected team, from
  `reference/subagent-overlap.md`.
- **Journey reviewers** (if `journey`): batches of at most three journeys from
  `config.json`, one team per batch, from `reference/subagent-journey.md`.
- **Stories reviewer** (if `journey`): one job, from `reference/subagent-stories.md`.
  It checks the user-stories repo itself: stories that no longer fit the docs,
  readers and goals the docs serve but no story covers, and whether the stories
  open-geo-service lists in `docs/project_description.md` still match the
  repo's copy.

Every job writes its own `findings_*.json` in the format in `reference/findings.md`,
so the jobs can run in any order and the report does not care who ran them.

**With subagents:** launch every job at once, in one message if the agent runs
them in parallel. Tell the user how many were launched. Do not do their work while
waiting and do not read their transcripts. When all have replied, check that each
expected `findings_*.json` exists and parses; rerun any subagent that failed or
reported tool errors.

**Without subagents:** do the jobs yourself, one at a time, in the order above.
For each job, read its brief and follow it exactly as a subagent would, including
the budget, the output file name and the "reply with" summary (keep that summary
as a note for the final reply instead of sending it). Finish one job and validate
its file before starting the next, so a long run can be resumed from the last
finished job. Tell the user the job count up front and give a one-line progress
note as each one finishes. If the run is too large to finish, prefer dropping
whole groups or journeys over covering every page thinly, and name what was
skipped in the reply.

## 3. Report

```
python3 report.py
```

The report opens with the journey outcomes (one row per reader), the counts, a
"Fix first" list (High findings with the widest reach) and an "Easy fixes" list
(`effort: small` and `confidence: confirmed`), and a "What the fix needs" table
that counts findings by `facts`: found (an agent can draft the fix), not found (a
person supplies the facts) and decision (the team decides first). If `report.py`
prints findings without effort, confidence or facts, a reviewer skipped the
fields: send that subagent back to set them, or set them yourself if you did the
job. Findings from `structure.py` are not counted there.

Before publishing, verify two or three "Fix first" findings and one or two easy fixes
yourself against the clones (open the file and line, confirm the claim). Drop or
downgrade any that do not hold, in the findings file, and rerun `report.py`.

**With an Artifact tool (Claude Code):** load the `artifact-design` skill, as the
Artifact tool requires, then publish `WORKDIR/report.html` with the Artifact tool
(icon `book`). The page already follows the artifact contract; do not redesign it.
It starts private; sharing is done from the page's Share menu.

**Without one:** the report is `WORKDIR/report.html`, a self-contained page with no
external dependencies that opens in any browser. If `WORKDIR` is a temporary
directory, copy the file to `docs-review-<today>.html` in the user's current
directory so it survives the session, and give that path. Sharing is up to the
user; do not upload it anywhere unless they ask.

Reply with: the link or path, the journey outcomes in one line each, counts per
check and severity, the number of easy fixes, three to five notable findings in one
line each, every `principle-conflict` and `principle-doubt` finding in one line each
(the team wants to hear about these even when they are Low), how many problems from
earlier reviews are fixed or still open, and what you verified. Do not paste the
whole list. If the user wants issues or fixes from the
report, that is a separate step they ask for.

## 4. Coverage

End the reply with the repos from `coverage.json` (the report also lists them under
"Repos not in the review"). Look at the new ones (created in the last 90 days) and
the ones with a docs folder or site config: read the README (`gh repo view <repo>`,
they are not cloned) and propose for each, in one line: add to Sources (with the row: team, group, docs
paths, nav), add to Not reviewed (with the reason), or decide later. Group the rest
in one line. Also say if a candidate needs the skill itself to change, not just a
row: a new team or group, a nav format `pick.py` and `structure.py` do not handle,
or docs that are not Markdown. Change `sources.md` or the skill only if the user
asks, as a separate step.

## 5. Docs question set (only when asked)

The docs question set (`docs-questions.yaml` in the stories clone) holds questions
readers of the stories ask, each with the facts a correct answer holds. Run it when
the user asks for it, after step 1, in `WORKDIR`:

```
uv run --with pyyaml python questions.py stories/docs-questions.yaml
```

It copies only the docs paths of the selected sources into `docs_only/`, lets a
`claude -p` agent answer each `current` question from those files alone, and grades
each answer against the facts: correct, not found or wrong. The answering agent runs
with its own system prompt, no settings files, no MCP servers and only Read, Grep and
Glob, confined to `docs_only/`, so it cannot fall back on the code, CLAUDE.md or
memory. Add `--include-proposed` to try questions nobody has approved yet; say so in
the reply, since their facts may be wrong. It needs the `claude` CLI and costs
roughly 0.05 to 0.10 USD a question with the default model.

Reply with the counts per outcome, every `wrong` question in one line each (check
first whether the fact still holds on the version the docs were read from: the clones
are the default branch, the facts name a release or commit), and the path of
`questions_results.md`. Compare with an earlier `questions_results.json` if the user
gives one.

## Principles

- Every finding has evidence a reader can open: a `file:line`, a URL or a quote.
- Neutral wording about the docs, never about people. The report is shared.
- Read-only: no edits, commits, issues or PRs during the review.
- Keep `sources.md` the single place that says which repos are reviewed and which
  are left out on purpose, and the user-stories repo the single place for journeys.
  The review proposes story and source changes; if the user asks to add or drop a
  source or a journey permanently, change the file there, as a separate step.
