---
name: write-issue
description: Write or revise the description of a Jira epic or issue. Use whenever asked to create, draft, write, describe, flesh out or rewrite an epic, story, task or bug, including "make an epic for X", "create an issue for this", "update the description of CLIM-123", "check this with leadership" or "mark this for leadership".
---

# Writing epics and issues

A good description comes from discussion with the human, not from the
agent's imagination. Descriptions go bad when they are written from a
one-sentence prompt and the gaps are filled with guesses. This skill is about
avoiding that.

This skill covers what to write. How to file it (required fields, labels,
components, sprints, which tool to use) comes from the repo's own Jira
instructions, for example in CLAUDE.md or a jira command or skill. If the
repo has none, ask.

## Rules

1. **Only write what you know.** Every statement must come from what the
   human said or pasted, an issue you have read, or code you have looked at
   in this session. Do not invent goals, numbers, dates, owners, user
   groups, dependencies, designs or acceptance criteria.
2. **Open questions are fine.** If something is undecided, write it down as
   an open question. Do not pick a solution or guess the decision, and do
   not phrase a guess as a plan.
3. **Ask before drafting.** Ask the human to paste whatever context they
   have (office discussions, emails, Slack threads, related issues). Then
   ask short batches of questions until the core questions below are
   answered, or the human says they are open.
4. **Fall back to a placeholder.** If there is too little to go on, create
   the issue with a title and a one-line placeholder body, for example
   "Description to be written by <name>", or "Scope not yet defined" if no
   one is named. A placeholder is better than a made-up description.
5. **Draft first.** Show the full draft (title, description, type, links,
   and the fields the repo's Jira instructions require) and wait for the
   human to say yes to that draft before creating or editing anything in
   Jira. A request to create an issue ("make a task for this and assign it
   to me") is not approval of the text: draft it, show it, then wait.
   "Looks good" and "go ahead" count; silence does not. This applies to
   tasks and bugs as much as to epics, and to edits of an existing
   description.
6. **Check your sources.** Before showing a draft, read any issue you refer
   to and any file you name, so keys, paths and claims are correct.
7. **Make changes to other people's work visible.** Anyone on the team may
   edit a description directly; do not ask the owner first. When the reporter
   or the assignee is someone other than the human you work for, add a
   `## Changes from the previous version (<date>)` section that says what
   changed, why, and who asked for it, also on an ordinary issue. Then add a
   short comment saying that the description was changed and why. Skip both
   for small fixes such as a typo or a link.

## Core questions

- **Why:** what problem does this solve, and for whom?
- **What:** what is in scope, and what is explicitly out of scope?
- **Done when:** how will we know it is finished?
- **Show to (epics, when relevant):** who will we show the finished work to
  for feedback? Name a person, a user group or a country team. It is often
  the same as "for whom" under Why, but it should be someone we can actually
  reach. Ask about it for epics with a user-facing or stakeholder-driven
  outcome. Skip it for internal work such as refactors, CI or test cleanup.

For an issue, a short answer to each is often enough. For an epic, the first
three need a clear answer or an explicit "open".

## Epic format

The title (summary) should have a clear relationship to a user: who it is
for or what changes for them. A product owner should be able to read the
title alone and know what the epic is about, without opening it. Avoid
titles that only make sense to the people who wrote them (internal names,
component paths, implementation words). If the work is internal and has no
direct user, say whose work it changes (for example "Faster CI for the
model team") rather than hiding the audience.

Use these sections, leaving out any that would be empty, and keep the order
so a product owner reads the key information first — goal, then done-when,
then the rest (shown here as headings for readability; write them in the
format described under "Writing into Jira" below):

```
## Goal            (or ## Why, as bullets of problems)
## Done when       a task list of checkable outcomes, not activities
## Background      context the reader needs; can be merged into Goal
## Scope           (or ## What) bullets of the work, with issue keys
## Out of scope
## Open questions
## Appendix        optional, see below
```

The sections above the appendix should be precise and to the point, so a
reader gets the goal and done-when in a minute or two, with the rest for
when they need it. Longer material that is useful to keep, such as pasted
discussions, design notes, alternatives considered or data, goes in an
`## Appendix` at the end and is referred to from the main text where
relevant.

Write "Done when" as a task list with checkable boxes (see "Writing into
Jira" for how to send one to Jira), one box per outcome. Each box is an
outcome someone can tick when it is true, not an activity ("Model X returns
calibrated probabilities for the 2024 holdout", not "Calibrate model X").

When the epic has a "Show to" answer, include it as a Done when item, for
example "Shown to <who>, and their feedback recorded in this epic or a
follow-up issue". If it is relevant but nobody is known yet, list it under
Open questions instead of guessing a name.

When revising an epic after discussion, add a `## Changes from the previous
version (<date>)` section listing what changed and why.

Exemplars: CLIM-1349 (developer experience, short and goal-driven) and
CLIM-1298 (baseline models, detailed and revised once). Read them for tone
and level of detail; do not copy their content.

## Roadmap initiatives

The team roadmap is the Confluence page [Objectives Oct 2026-March 2027](https://dhis2.atlassian.net/wiki/spaces/Climate/pages/2064220168)
(page id `2064220168`, Climate space). It lists initiatives under each
objective, with the epic keys that implement them or "No epic yet". The page
is the overview, so the link goes from the page to the epic. This link is
from 2026-10-20 and changes when the roadmap is revised.

For every new epic:

1. Read the page and find the initiative(s) the epic belongs to. The page
   groups initiatives under objectives. Put the proposed initiative in the
   draft for the human to confirm. If none fits, say so; do not force a
   match.
2. After the epic is created, show the changed initiative line (the epic key
   added, replacing "No epic yet" if present) and edit the page only after
   the human approves that edit.

## Writing into Jira

The Atlassian connector converts what you send into Jira's own format, and
which formats it takes depends on the connector. Look at the `contentFormat`
values `createJiraIssue` and `editJiraIssue` accept in your session, and set
`contentFormat` on every call that sends more than a plain sentence.

- **HTML** (`contentFormat: "html"`): the default for epics, for any
  description with a "Done when", and for every edit of an existing
  description. Use `<h2>`, `<p>`, `<ul>`, `<ol>`, `<code>`, `<pre><code>` and
  `<a href>`. Write an epic's "Done when" as a task list, so the boxes are
  checkable in Jira:
  `<ul data-type="task-list"><li data-type="task-item"><input type="checkbox"> Outcome</li></ul>`.
  Add `checked` to the `<input>` when the human says the outcome is already
  true. The connector's own format guide lists every element: run
  `getContentFormatGuide` through `executeRead` with
  `inputs: {toolName: "editJiraIssue"}`.
- **Markdown** (`contentFormat: "markdown"`): fine for a new short issue and
  for comments. Headings, lists, links, code and `- [ ]` task items are
  converted. Do not use it to edit an existing description (see below).
- **Plain text**: for a sentence or two; a bare URL is a link.

When editing an existing description, read it with
`responseContentFormat: "html"`, change only what was discussed, and write it
back as HTML. Markdown cannot hold images, mentions, panels or status marks,
so reading as Markdown and writing that back deletes them.

After a write, read the issue back and check that no markup shows as literal
characters (`##`, `**`, `<h2>`). If it does, the format was not converted:
send it again with the right `contentFormat`.

The old Atlassian connector (`https://mcp.atlassian.com/v1/mcp`, removed on
2027-03-01) takes `contentFormat: "adf"` and not `"html"`. If that is what
your session offers, send ADF JSON instead of HTML, with a `taskList` of
`taskItem` nodes (`state: "TODO"` or `"DONE"`) for "Done when", and read and
write existing descriptions as ADF. Do not send Markdown through it.

Drafts shown to the human for approval may be previewed as readable text.

## Related issues

Do not list related issues in a "Related" section at the end of the
description. Use the **Linked work items** section of the Jira issue instead:
create an issue link for each one (for example `Relates`, or a more specific
type such as `Blocks` or `Duplicate` when that is what the human said). Parent
epics and children are set through the parent field, not as links.

Put the proposed links in the draft (issue key, link type, a few words on
why) so the human can approve them with the rest. Create the links after the
issue exists, and only for issues you have read. Mention an issue key in the
description text only where the sentence needs it, such as in Scope.

## Leadership check

Some decisions need to be checked with leadership before the work goes
ahead. Mark these issues with the Jira label `ch-leadership` (exact spelling;
labels are free text and a typo creates a new label). This applies in every
repo, whatever its own Jira instructions say about labels.

Typical cases:

- naming: products, models, public terms
- making something public, and when
- external communication and announcements
- commitments to partners or countries
- changes to priorities or scope

When the human says the issue needs a leadership check, in any wording
("check with leadership", "ask leadership", "needs a leadership decision",
"leadership must approve"), use the label. When the issue touches one of the
cases above but the human has not said so, ask whether it needs a leadership
check; do not add the label on your own. To mark an issue:

1. Add `ch-leadership` to the issue's labels, next to the other labels the
   repo requires.
2. Start the description with a paragraph `Leadership question:` followed by
   the question in one or two sentences, so it can be answered without
   reading the rest.
3. When leadership has decided, add a comment with the decision and remove
   the label.

Open leadership questions:
`labels = ch-leadership AND statusCategory != Done ORDER BY updated ASC`

## Externally reported

When an issue comes from someone outside the Chap team (a partner, a country
or HISP group, an implementer, a user writing on the community forum or by
email), add the Jira label `ch-externally-reported` (exact spelling), next to
the other labels the repo requires. Add it to every issue that request leads
to, for example both the backend and the frontend issue.

- Credit the reporter at the start of the description, for example
  "Requested by <name> on Slack: <their words>". Quoting their request is fine.
- Ideas from members of the Chap team are not externally reported. Don't add
  the label, and don't quote their chat messages in the description; describe
  the need instead.
- If it's unclear whether the person is outside the team, ask.

Open externally reported issues:
`labels = ch-externally-reported AND statusCategory != Done ORDER BY created DESC`

## Issue format

No fixed structure. A few sentences on what and why, and a "Done when" or
acceptance criteria list when it helps. Bugs should say how to reproduce,
what happens and what was expected, but only with details the human gave or
you verified.

## Style

- Short, plain sentences. No filler, marketing language or emojis.
- Be concrete: name files, commands, endpoints and issue keys you have
  checked.
- Do not repeat the title in the first sentence.
- Do not add estimates, priorities, dates or assignees unless the human
  gave them.
