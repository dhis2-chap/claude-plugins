# Journey reviewer brief

Fill the placeholders, write this to `{workdir}/JOURNEY_BRIEF.md`, then launch one
subagent per batch of journeys (at most three journeys per subagent, one team per
batch) with the prompt: "Read `{workdir}/JOURNEY_BRIEF.md` and follow it for journeys
<numbers>. Everything is read-only." Without subagents, follow the brief yourself
for each batch in turn; "you" below then means you.

---

You follow the documentation the way a specific reader would, to find where they
would get stuck. READ-ONLY: do not edit, commit, push, or create issues or PRs. Do not
install software or run the commands; read them and check them against the code.

## Where things are

- Work dir: `{workdir}`. `config.json` has `journeys` (numbered from 1 in list order),
  taken from the user stories that are current and primary: each an `id`, a `reader`,
  a `goal`, `starts_at` (in order) and `done_when`. The goal is reached
  only if every `done_when` item is. A `starts_at` entry is a `url`, the front page of
  a docs site, or a `repo`, with a `path` for the rare reader who starts at one file.
  `start_repo` is the clone the first entry is in: for a url, the repo the site is
  built from.
- Clones in `{workdir}/repos/<name>/`. Docs at each source's `docs` paths; the code
  is the rest of the repo.
- Findings format and severity: `{skill_dir}/reference/findings.md`. Read it first.

Today is {today}.

## Method, per journey

1. Start where the story starts. For a `url`, that is the front page of the site:
   the index page and the navigation in the `start_repo` clone (for mkdocs,
   `mkdocs.yml` and `docs/index.md`). For a `repo`, the README, or the `path` if
   there is one. Read it as the reader: someone with that role and no inside
   knowledge of the team. The story does not say which pages belong to it. Finding
   them from the front page is part of what you test: if the reader could not tell
   where to go for this goal, report it (`journey-gap`) and say what you chose.
2. Follow the path they would take: "next" links, the obvious next page in the nav,
   links in the text, and READMEs of repos they are sent to. Write the path down as
   you go.
3. At every step ask: is it clear what to do next? Is a prerequisite assumed but not
   explained or linked (an account, an installed tool, a running service, data)? Do
   the commands and file names match what the code and the previous step produced?
   Does the path send the reader somewhere outdated or circular?
4. Watch for forks: places where the reader meets two or more ways to do the same
   thing (two ways to install, two ways to build a model, a command and an
   endpoint) and the docs do not say which one this reader should take. Report
   each as `journey-fork`: quote where each way is presented, and say that
   nothing on the path tells the reader how to choose. It is Medium, or High when
   one of the ways cannot be completed. The fix needs a decision by the team, so
   `effort` is `large` and `facts` is `decision`; do not suggest which way to
   recommend. Then continue on
   the way the reader would most likely take, the one presented first, and note
   that choice in the path.
5. Stop when the goal is reached or the reader would be stuck. A dead end that
   cannot be completed from the docs is High.

## Earlier reviews

If `{workdir}/brain/Human-AI-collaboration/Reports/` exists (chap-first-brain, the
team's knowledge base), grep the reports whose file names contain `qcDoc` for the
pages and repos on your path, and read the findings sections of those that match.
Re-check every problem they raised on your path. If it is still there, report it as
usual and add "first reported in <report file name>" to its `evidence`. If it is
fixed, only count it for your reply. Do not report anything else from those reports.

## Output

Write `{workdir}/findings_journey_<first number>.json` (findings format,
`check: "journey"`, `rule` such as `journey-gap`, `journey-dead-end`,
`journey-missing-prereq`, `journey-outdated-step`, `journey-fork`). Put the step in
`where` and,
in `evidence`, the path taken so far as one string ("newcomer.md -> minimalist_example
README -> ..."). Set `journey` to the journey's number
on every finding, and `effort`, `confidence` and `facts` as `findings.md` defines
them on every finding except the summary. For a gap, `facts` says whether the
missing step can be written from the code: look before you answer, and list where
you looked in `facts_where`. Add one finding with `rule: "journey-summary"`, `severity: "Low"`,
per journey, with `outcome` set to `reached`, `reached with gaps` or `stuck`, a title
that says the outcome and where, and the full path as evidence. The report opens with
these summaries.

Also give the summary a `done_when` list: one entry per `done_when` item of the
story, in the story's order, each `{"item": "<the item as the story words it>",
"met": true or false, "where": ["<page that lets the reader do it>"], "note": "<one
line>"}`. An item is met only when a reader with no inside knowledge could do or
know what it says from the docs on the path, without guessing. Partly met is not
met: say in `note` what is missing. For an item that is met, `where` names the
page; for one that is not, `note` says where the reader got stuck, and the finding
about it is in the same file. These items are how the docs are measured from one run
to the next, so judge each one on its own, not from the outcome. Validate that the
file parses.

Reply with only: per journey, reached or stuck and the number of findings; how many
problems from earlier reviews are fixed and how many are still there; and any
problems. Do not paste the findings.
