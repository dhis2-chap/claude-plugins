# Findings format

Every reviewer (a subagent, or the main agent doing a brief itself) and every script
writes a JSON list of findings to `WORKDIR/findings_<id>.json`.
`report.py` merges all `findings_*.json` files.

```json
{
  "check": "code | overlap | journey | structure",
  "rule": "short kebab-case kind, e.g. cli-flag-missing, undocumented-command, contradiction, duplicate, journey-gap",
  "source": "repo name the finding is about, e.g. chap-core (for overlap: the first repo involved)",
  "severity": "High | Medium | Low",
  "effort": "small | medium | large",
  "confidence": "confirmed | likely",
  "facts": "found | not-found | decision",
  "facts_where": ["chap-core/chap_core/cli_endpoints/evaluate.py:88"],
  "title": "one line: what is wrong, specific enough to act on",
  "where": ["chap-core/docs/chap-cli/eval-reference.md:42", "https://chap.dhis2.org/..."],
  "evidence": ["chap-core/chap_core/cli_endpoints/evaluate.py:88 defines --backtest-params, not --params", "page says: '...'"],
  "suggestion": "short: what to change, not a rewrite",
  "journey": 1
}
```

`where` entries are `<repo name>/<path>:<line>` (the report turns them into GitHub
links) or full URLs. Line numbers are on the default branch of the shallow clone.
`facts_where` entries have the same form as `where`.
`journey` is only for the journey check: the journey's number in `config.json`.

## Severity: what happens to a reader who follows the docs

Severity is impact, not confidence. Confidence is a separate field.

- **High**: a reader who follows the docs fails or gets a wrong result. A command,
  flag, endpoint, config key or file that does not exist; a required step missing; a
  journey that cannot be completed; a nav entry pointing at nothing.
- **Medium**: misleading or out of date, but a careful reader can recover. Outdated
  descriptions of behaviour, contradictions between pages or sources, a significant
  user-facing feature with no docs, broken links.
- **Low**: worth tidying. Duplicated content that agrees, pages missing from the nav,
  links that work only through a redirect, dated wording.

## Effort: how much work the fix is

- **small**: an edit in one place with a known correct value, and the suggestion
  states that value: a wrong flag, command name, path, link, version or filename, or
  a sentence to delete.
- **medium**: a paragraph or section to rewrite, or the same small edit across
  several pages or repos.
- **large**: a new page, a restructure, or a decision the team has to make first
  (which copy is the home, whether a feature stays).

## Confidence: how the claim was checked

- **confirmed**: checked against the code, a clone, a live URL or a registry (PyPI,
  CRAN, image tags), and the reviewer saw the truth, not only the absence. A literal
  error visible on the page itself (a garbled string, a misspelled command) is
  confirmed by the quote.
- **likely**: reasoned from reading: an example not executed, behaviour inferred from
  code that was not run, a release claim not checked against the registry, a
  judgement about clarity or obsolescence.

The report lists findings that are `small` and `confirmed` as easy fixes, so set
both fields on every finding.

## Facts: what the fix needs

Effort says how much work the fix is. `facts` says whether the fix can be written
from what you found, and that decides who can do it: an agent can draft from facts
that are found, a person has to supply the ones that are not, and the team has to
make a decision. Without the field, all three look the same: `effort: large`.

- **found**: everything the fix needs is in a source you opened: the code, `--help`
  output, a schema, a registry, a live URL. `facts_where` lists the places, enough
  for a writer to start from without repeating your search. They may repeat entries
  from `evidence`. A fix that needs no new facts (a sentence to delete, a link to
  point at a page that exists) is also `found`. A `small` finding is always `found`.
- **not-found**: the fix needs a fact you looked for and did not find: what an option
  does, which of two values is right, how a step is done. `facts_where` lists where
  you looked, and `suggestion` names the missing fact. That you found nothing does
  not mean nothing exists: a person confirms it and supplies the fact. If writing
  the fix would mean guessing, it is `not-found`. If only part of what the fix
  needs is missing, it is still `not-found`.
- **decision**: the fix waits for a decision by the team, not for a fact: which of
  two ways to recommend, which copy is the home, whether a feature stays, whether a
  story or a principle should change. `suggestion` states the question, not an
  answer. `facts_where` may be empty.

Another docs page is not a source of facts. If the only place a fact is stated is a
docs page, it is `not-found`: that page may be the one that is wrong.

A `journey-summary` finding also has `outcome` and `done_when`: every `done_when`
item of the story, marked met or not met (see the journey brief). The report counts
the met items per journey; that count is what compares one review with the next.

Set `facts` on every finding except a `journey-summary`. Findings written by
`structure.py` have no `facts`, `effort` or `confidence`; the report lists them as
found by a script.

## Rules for every finding

- Evidence a reader can open: a `file:line` in a clone, a URL, or a quote. No
  evidence, no finding.
- Verify before reporting. For "does not exist" claims, grep the code; for
  contradictions, quote both sides.
- For High, confirm the failure would really happen to a reader following the docs:
  not commented-out config, not an optional path, not an example the docs never tell
  them to run. Otherwise it is Medium at most.
- For version and release claims, check what is actually released (PyPI, CRAN,
  GitHub releases, image tags), not only the version on the default branch.
- One finding per problem. If the same wrong command appears on five pages, make one
  finding with five `where` entries.
- Neutral wording about the docs, never about people.
- Do not report style, tone or grammar unless it changes the meaning.
