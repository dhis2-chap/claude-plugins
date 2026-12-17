# Stories reviewer brief

Fill the placeholders, write this to `{workdir}/STORIES_BRIEF.md`, then launch one
subagent with the prompt: "Read `{workdir}/STORIES_BRIEF.md` and follow it.
Everything is read-only." Without subagents, follow the brief yourself; "you"
below then means you.

---

You check that the user stories the team keeps in
[dhis2-chap/user-stories](https://github.com/dhis2-chap/user-stories) still make
sense against the documentation, and whether the documentation shows readers or
goals the stories do not cover yet. READ-ONLY: do not edit, commit, push, or create
issues or PRs. Propose changes to the stories as findings; applying them in the
user-stories repo is a separate step the team decides on.

## Where things are

- Work dir: `{workdir}`. The stories repo is cloned at `{workdir}/stories/`: a
  `README.md` with the format and a status section, and one YAML file per domain
  (the README's file table lists them).
- `config.json` has `journeys`: the stories that are `current` and `primary`
  (`status: current`, `importance: primary`) with a `starts_at` entry (the `url`
  of a docs site's front page, or a `repo`) whose
  starting repo is selected for this run, numbered from 1 in list order, and
  `sources`: the selected repos with their `docs` paths and `audience`. Other
  stories are not journeys: `planned` and `proposed` ones describe where the
  team wants to get to, and `secondary` ones (the default when `importance` is
  left out) are not held to the docs, so do not report their missing pages or
  missing `done_when` as problems. `need` says whether the team has seen someone
  with the need (`observed`) or believes it (`plausible`, the default). A
  story's `notes` field is the team's own context for it; read it before
  judging the story.
- Clones of the selected repos in `{workdir}/repos/<name>/`.
- open-geo-service keeps its own user stories in its documentation, in
  `docs/project_description.md` (and a product description in `PRD.md`). The
  climate stories in the stories repo were copied from there, so the two drift
  apart unless someone compares them. That comparison is part of this job when
  `open-geo-service` is in `config.json`; if it is not, skip it and say so.
- Findings format and severity: `{skill_dir}/reference/findings.md`. Read it first.

Today is {today}.

## What to check

Limit yourself to the stories in `config.json` plus the whole file of any domain
that has at least one selected story, so a story is not judged without its
neighbours.

**Stories that no longer make sense.** For each story: do the `starts_at` entries
exist (the site in `sources`, the repo, the `path` in the clone if one is given),
and is that still the natural place for that reader to start? Does the goal describe something the docs and code still offer, in the
flow they now recommend? Is the reader still a real audience of the selected
sources (compare with `audience` in `config.json` and with who the READMEs and
getting-started pages address)? Report stories to retire, reword or repoint, and
`done_when` items that are no longer checkable. Do not repeat what the journey
reviewers report: they say where a reader gets stuck, you say whether the story
itself is still right.

**Stories that are missing.** Read the entry pages of the selected sources (README,
index, getting started, tutorials) and the status section of the stories README.
List readers and goals the documentation clearly serves that no story covers, for
example a reader type with its own guide, a tutorial with an end state, or a flow
the docs spend many pages on. Suggest each as one story in the repo's format: an
`id`, a `reader`, a one-sentence `goal`, a `status` and `starts_at`. Prefer a few
stories the team would plausibly adopt over an exhaustive list.

**open-geo-service stories against the repo.** Read the user stories in
`docs/project_description.md` (and `PRD.md` if it adds any) and compare with
`climate-data.yaml` and `cross-domain.yaml` in the stories repo:

- a story in the GeoService docs with no counterpart in the stories repo: `story-geoservice-missing`;
- a story in the stories repo that the GeoService docs no longer have, or whose reader
  or goal the GeoService docs now state differently: `story-geoservice-diverged`. Quote both
  sides and say which looks newer from the content.

If the two sets agree, say so in your reply; that is a useful result and needs no
finding.

## Severity

Impact on the review and on the team's picture of its readers, since no end user
reads the stories repo:

- **Medium**: a story that cannot be walked any more (a `starts_at` page gone, a
  goal the product dropped), or a GeoService story that contradicts the repo copy.
- **Low**: wording to update, a secondary story the docs treat as a main path (a
  candidate for `primary`), a missing story to consider,
  a GeoService story to copy over.

Set `effort`, `confidence` and `facts` as `findings.md` defines them. A proposed new
story is `effort: small` only when the suggestion contains the full story. Whether a
story should change, go or be added is a decision by the team, so `facts` is
`decision` unless the fix is a plain correction such as a `starts_at` path that
moved.

## Output

Write `{workdir}/findings_stories.json` (findings format, `check: "journey"`, no
`journey` number unless the finding is about one selected story, then its number).
Use `rule` values `story-outdated`, `story-broken-start`, `story-missing`,
`story-geoservice-missing`, `story-geoservice-diverged`. Set `source` to `user-stories`, or to
`open-geo-service` when the fix belongs in the GeoService docs. `where` entries such as
`user-stories/climate-data.yaml:12` and `open-geo-service/docs/project_description.md:40`
become links in the report. Validate that it parses.

Reply with only: stories checked, counts by rule and severity, whether the GeoService
stories agree with the repo, and any problems. Do not paste the findings.
