---
name: write-docs
description: Rules for writing and editing documentation in the Chap team's repos (chap-core, chap-site, the Modeling App guides, chapkit, the SDKs, the model examples and their READMEs). Use whenever asked to write, draft, update, fix, split, merge or move a docs page, tutorial, how-to, guide, reference page or README, including "document this feature", "update the docs for this change", "add a how-to for X" and "fix this finding from the docs review", and when a code change you are making means the docs have to follow. Covers what type a page has (the `page_type` field), where facts may come from, and what to write when a fact cannot be found.
---

# Writing docs

An agent that writes documentation fills gaps with commands, options and behaviour
that sound right. The reader cannot tell which sentences were checked and which
were guessed, and neither can the next agent that reads the page. These rules keep
every statement traceable to the software, and keep each page to one job so there
is one way to check it.

The `docs-review` skill in the same plugin reviews against the same rules.

A repo can have its own docs instructions (`AGENTS.md`, `docs/AGENTS.md`, a
contributor guide) on how to build the site and how code blocks are tested. Read
them first. They decide what is specific to that repo; this skill decides the rest.

## Before you write

1. **Find the reader.** The team's user stories are in
   [dhis2-chap/user-stories](https://github.com/dhis2-chap/user-stories): who the
   reader is, where they start (`starts_at`) and what they must be able to do
   (`done_when`). Find the story the page serves. If none fits, say so and ask who
   the page is for. Do not make up a reader.
2. **Look for what exists.** Search the repo's docs, and the other sources in
   `sources.md` of the `docs-review` skill, for pages on the same subject. Correct,
   merge or delete before you add: a second page on a subject is where
   contradictions start. Propose a new page only when no existing page can hold the
   content without breaking its type.
3. **Decide the page type**, below.

## Page types

A page has one type. The type says what the reader came for, what the page leaves
out, and how the page is checked.

| `page_type` | The reader wants to | The page holds | The page leaves out | Checked by |
|---|---|---|---|---|
| `tutorial` | learn by doing, starting from nothing | one path from start to end, each step with what the reader should see | choices, option lists, background (link to them) | someone who did not write it follows it in a clean environment |
| `how-to` | get one task done, knowing the basics | the steps for that task, the recommended way, prerequisites as links | option lists (link to the reference), teaching | running the steps |
| `reference` | look up what exists and what it means | everything, in the order of the thing it describes, stated plainly | steps, advice, reasons | comparing with the thing itself: nothing missing, nothing extra |
| `explanation` | understand why and how it fits together | concepts, trade-offs, decisions | commands to follow, option tables | someone on the team who knows the subject |
| `landing` | find the right page | who the section is for, and links | facts that belong to the pages it links to | every link resolves |

The type is recorded in the page's frontmatter:

```yaml
---
page_type: how-to
---
```

- **The field is a promise.** It says the page keeps the contract of its type, so a
  reviewer can hold the page to it. Set it when you have written or fixed the page
  so that it does.
- **A mixed page gets no field.** A page that is reference, explanation and how-to
  at once stays unmarked until it is split. If splitting is not your task, leave it
  and say so when you hand over.
- **No field means not classified yet**, not that something is wrong. Do not add
  the field to pages you have not worked on.
- Keep the other frontmatter keys a page has (the Modeling App guides have `title`,
  `description`, `order` and `category`).
- If the repo's site builder fails on the field or shows it to readers, stop and
  report that. Do not work around it.

**READMEs have no frontmatter**, because GitHub shows it as a table at the top.
The README of a repo with a docs site is a landing page: what the repo is, and
links into the site. The README of a repo with no docs site is all the
documentation that repo has, so it can hold more than one type. Give each type its
own section, and keep to the contract inside the section.

The menu of a site stays grouped by reader. The type belongs to the page, not to
the navigation, so do not move pages between menu sections to sort them by type.

## Where facts come from

**The software, never another docs page.** A docs page is a claim about the
software, and it may be out of date. A hand-written option table in chap-core was
missing several options that `--help` listed; an agent that copied from the table
would have repeated the hole. Read other pages to find out what exists and to link
to it, not to learn what is true.

| Kind of fact | Source |
|---|---|
| A command and its options | the output of `--help`, run now, and the code that defines the command |
| An endpoint, its fields and responses | the route and schema code, or the generated OpenAPI schema |
| A config key, a file format, a column | the class or parser that reads it |
| What happens when the reader does something | the code and its tests; run it when you can |
| A version, an install command, an image tag | what is released (PyPI, CRAN, GitHub releases, image tags), not the default branch |
| Text and steps in a user interface | the app's source or the running app |
| What a word means in Chap, and how a name is written | [`terminology.yaml`](https://github.com/dhis2-chap/user-stories/blob/main/terminology.yaml) |

Where the repo can generate a reference page from the code, generate it and do
not write it by hand.

**The code shows what is possible, not what the team recommends.** These come from
a person or from something the team has written down, never from reading the code:

- which of several ways is the recommended one, and which are legacy and should
  not be documented further
- why something is the way it is
- what is planned
- who a feature is for

For the team's positions, read
[`principles.yaml`](https://github.com/dhis2-chap/user-stories/blob/main/principles.yaml);
only a principle with status `current` is one.

**Which way is recommended is written in the docs, not in a list beside them.** The
reader needs it as much as you do, and a separate list would be a copy that goes
out of step. So:

- Look for the page that already says which way to take. A recommendation on a
  docs page is a decision by the team, not a fact about the software, so you may
  rely on it. If two pages recommend differently, or the page is older than the
  code it describes, ask.
- If the code offers two ways to do the task and no page says which to take, ask.
  Do not pick the one that looks newest.
- When a person has decided, write it where the reader meets the choice: which way
  to take, and who the other way is for. Put a short note with a link on the pages
  for the other way, so a reader who lands there sees it too.
- A feature that should get no new docs is marked deprecated in the code. Then the
  review stops reporting it as undocumented, and nobody has to remember it.

**When you cannot find the source, write a `TODO(human)`, not a sentence:**

```
TODO(human): which of `--a` and `--b` is recommended for a first run. Both are
accepted by the command; nothing in the repo says which to prefer.
```

Put it in the page, where the fact belongs, as visible text. Say what is missing
and where you looked. A gap that is marked gets filled; a plausible sentence gets
merged. That you did not find something does not mean it does not exist, so never
turn "not found" into "not supported".

## How much process

**A small fix** (a wrong option, path, link, version or name): check the new value
against the source, search for the old value on other pages and in other sources,
and fix every place.

**A new page, a rewrite or a split:** write a fact sheet first, and write the page
from the fact sheet alone.

1. Write the fact sheet: every statement the page will make, each with its source,
   and a list of what you looked for and did not find.

   ```
   Fact sheet: <page>
   Reader and story: <story id, or who said who the page is for>
   Page type: <type>
   Recommended way: <the page that states it or who said it, or TODO(human)>

   Claims
   1. <statement>. Source: <repo>/<path>:<line>
   2. <statement>. Source: output of `<command> --help`, run <date>

   Not found
   - <what>. Looked in: <where>

   Not run
   - <command or step you could not run, and why>
   ```

2. Show it to the person you work for and wait. They approve it, correct it and
   fill the gaps. The fact sheet is shown in the conversation or the pull request;
   it is not committed.
3. Write the page from the approved fact sheet and these rules. If you need a
   statement that is not on the sheet, add it to the sheet with its source first.
   What is still open becomes `TODO(human)` in the page.

The fact sheet is the step that keeps invention out: a person can check twenty
sourced lines much faster than they can spot the one invented sentence in a
finished page.

## Writing the page

- **Each fact has one home; other pages link to it.** A how-to names the options
  its steps need and links to the reference for the rest. An option table that
  exists in two places goes out of step.
- **Use the team's words.** Check terms and names against `terminology.yaml`. The
  platform is written "Chap", except in code and repo names.
- **A new page goes in the navigation**, in the menu section of its reader. A page
  outside the navigation is not found.
- **When you move, rename or delete a page**, search for links to it, in this repo
  and in the other sources, and for stories that start at it. A story is changed
  with a separate pull request to dhis2-chap/user-stories.
- Short, plain sentences. No marketing language. Do not explain what the reader
  did not ask about.

## Before you hand over

- Run every command the page tells the reader to run. If you could not run one,
  say which and why. Do not present it as checked.
- Run the repo's docs build and docs tests, as its own instructions say.
- Report: the sources you used, every `TODO(human)` you left, pages you merged or
  deleted, mixed pages you left unmarked, and what you did not run.
- You wrote the page, so you are not the one who checks it. Say what is left for
  others: a fresh agent or a person compares the page with the code, and for a
  tutorial or how-to, someone who did not write it follows the path.
