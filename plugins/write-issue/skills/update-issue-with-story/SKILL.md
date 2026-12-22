---
name: update-issue-with-story
description: Propose a user story, or a plain-language summary for non-technical stakeholders, for one or more existing Jira issues, and add it to their descriptions once approved. Use for "write a user story for CLIM-123", "what is CLIM-123 for, in plain words?", "explain this issue to stakeholders", "does the story on CLIM-123 fit the issue?", "add user stories to CLIM-900 to CLIM-920", "do this for every GeoService issue in the sprint" and similar.
---

# A user story or plain summary for existing issues

The user gives one existing Jira issue, or several (see "Several issues").
Read each one, work out what the issue itself is for, and propose a short
section for the ticket that people who don't know the system (funders,
ministry staff, partners, managers) can understand:

1. **A user story**, if the issue honestly has one: who gets something,
   what they can do, and why. Otherwise **the impact on the user**, in one
   or two sentences.
2. **What this changes**: a few sentences without jargon.

Nothing is written to Jira until the user approves the text and where it
goes.

All Jira work goes through the Atlassian MCP. If its tools are not in the
session, say so and ask the user to paste the issue instead.

## Rules

1. **The story is about this issue, not the goal behind it.** Ask what is
   true when *this* issue is done, and who that matters to. Often that is the
   team, not an end user. A test run, a spike or groundwork such as a
   refactor serves a user story, but it is not that story. Don't borrow the end
   user's story for it: name the story it serves instead (see "Kinds of
   issue").
2. **Only what the sources say.** Every part of the story and the summary
   must come from the issue, its parent, its links, its comments, a user
   story or a term you have read, or what the user tells you. Don't invent
   users, numbers, dates, partners or benefits.
3. **Use existing readers and stories.** The team's readers and stories are
   in [dhis2-chap/user-stories](https://github.com/dhis2-chap/user-stories)
   (see "Sources"). The "who" of a story is a reader from `readers.yaml`,
   written with its `name` ("As a data manager"), or the team itself for a
   test the team runs. When the issue names a role that is not in the file
   ("an instance operator"), use the reader whose description covers it
   ("implementer") and say so in Part 2. When neither the issue nor its
   sources name anyone, don't guess a reader for an "As a ..." line: write
   "Impact on user" with "users" instead, and suggest a reader in Part 2.
4. **Use the team's terms.** Check names against `terminology.yaml` in the
   same repo, and never use a wrong or old name. Write product names as the
   team does, without spelling them out: "GeoService", not "GeoService (Open
   Geo Service)"; the same for "Chap", "DHIS2" and "the Modeling App". This
   goes before the advice in `terminology.yaml` to spell a name out for
   outsiders: the ticket already says which product it is about. A term
   the file doesn't have is not an error: use the issue's word, or describe
   it, and list it under open questions.
5. **The "so that" says what the thing is for,** not which inconvenience
   goes away. "So that I don't have to edit a file and restart the server" is
   why the new way is easier; it doesn't tell a reader why anyone wants the
   thing at all. Test: would someone who has never heard of it know what it is
   good for? The same goes for "Impact on user".
   - When the issue doesn't say, look in the linked issues: the one that
     introduces the thing, the one that shows it to users, and the ones that
     build on it.
   - **When it isn't clear there either, ask the user.** Say what you found,
     give your best guess if you have one, and don't draft a story around the
     guess. With several issues, draft the clear ones and put the questions
     for the rest together at the end of the reply.
   - A purpose put together from several sources can be used, but say in
     Part 2 which issues it comes from, and what else has to be done before
     users get it. The ticket text itself carries no "(inferred)" marks.
6. **Every issue gets its own reading.** In a bulk run too, each text comes
   from that issue's own sources. Don't reuse a sentence from one issue on
   the next because they look alike.

## Steps

1. **Read the issue** with its description, comments and linked issues
   (view `evidence`, and `listJiraIssueComments`). Its "Done when" (or
   "Acceptance", or any list of criteria) is the anchor: it says what the
   issue delivers. Then read around it, because the
   "why" is often elsewhere:
   - up: its parent; if it has none, what it `implements` (a roadmap story
     or a ROADMAP idea). `implements` links can point either way: what
     implements this issue is below it, what it implements is above
   - down: for an epic or an umbrella, its children (key, kind and status).
     A Task with sub-tasks, or a list of linked steps, is an umbrella too.
     Go two levels down only when the children are epics
   - sideways: any issue it links to or names in its text that explains what
     the thing is for (rule 5)
   - a linked pull request only when the description doesn't say what was
     delivered, or the status is unclear (Jira says Backlog, the PR is
     merged). Check which issue the PR is for before counting it as this
     one's delivery. If you can't open it, say so; don't guess its state

   If the work looks done while Jira says it is open (the comments, a linked
   issue or the code say so), tell the user where you saw it, and propose
   closing the issue before adding text to it.

   If the issue will publish or create something (a dataset, a page, a
   package), look at the place where it will go before calling it new. If
   something like it is already there, say in the ticket text what will be
   different, and list it under open questions.

   The Jira type says nothing about the kind: a "User Story" issue can be
   an umbrella, a "Task" a mini-epic.
2. **Read the sources** (below): the readers and all four story files.
   They are short, and the closest story is often in `cross-domain.yaml`,
   not the file for the issue's component.
3. **Decide the kind of issue** (below), and write what the issue delivers
   in one line. If it is done, write it in the past tense.
4. **Check an existing story.** If the issue already has a user story (in
   the description, a comment or a story-shaped title), compare it with
   step 3: does it fit, and if not, why? For example, it describes the end
   user's goal while the issue is a test the team runs before them. Say if
   its "who" is not a reader in `readers.yaml`. A parent's story is judged
   only when this issue has none and the user asks.
5. **Draft** in the format below.
6. **Show the draft** (Part 1, then Part 2) and ask where it goes: a
   section at the top of the description (the default), a comment, or
   nowhere (the user copies it).
7. **Write it**, once approved. Follow "Writing into Jira" and rule 7
   ("Make changes to other people's work visible") in the `write-issue`
   skill. Read the description with `responseContentFormat: "html"` right
   before the edit, add or replace only this section, and send the rest back
   unchanged. If the old description starts with text rather than a heading,
   put `<hr>` and `<h2>Background</h2>` between the new section and the old
   text. Read the issue back and check that the old text is all there.

## Several issues

The user can give a list of keys, a range ("CLIM-900 to CLIM-920"), an epic
("the children of CLIM-1724"), a sprint or a JQL query.

1. **Find the issues** with one JQL search and list them: key, title, status,
   and whether each already has the section. For a range, epic, sprint or
   query, show the list and wait for an answer before drafting. When the user
   named the issues and there are 10 or fewer, don't stop: show the list and
   the drafts in one reply, and mark the ones you would skip. A range is
   `project = CLIM AND key >= CLIM-900 AND key <= CLIM-920`.

   **Components:** the skill works for every component, so never leave an
   issue out because of its component unless the user asked for that. Issue
   numbers run across the whole project, so a range, sprint or query often
   mixes components. If the user didn't say which ones they want, say how many
   open issues each component has (and how many have none), and ask which to
   include, with "all" as an option. Don't ask when there is only one, or when
   the user listed the issues by key or gave an epic.
2. **Leave out issues that are Done or Closed.** Add
   `AND statusCategory != Done` to the search, don't draft for them, and say
   in one line which ones were left out. This goes for issues the user listed
   by key too. Include them only when the user asks for finished issues.
3. **Propose what else to skip,** and let the user decide: issues that look
   done while Jira says they are open (step 1 under "Steps"), that already
   have the section, or that have no description to work from. Never fill in
   an issue that is too thin; list it as "needs a description first".
4. **Agree on the size.** Above 10 issues, say how many there are and work in
   batches of 10, so that the user can correct the first batch before the
   rest is drafted. Corrections apply to all later batches.
5. **Read the shared sources once** (readers, stories, terms, and a parent
   that several issues share), then follow steps 1 to 5 for each issue.
6. **Show one batch at a time:** Part 1 for each issue in full, with Part 2
   cut to two or three lines (kind, story ids, what is inferred or open).
   What is the same for all, such as the check and what else would be
   written, is said once at the end, after the issues that need a closer
   look.
7. **Get approval per issue.** The user can approve all, or name the ones to
   change or drop ("all but CLIM-904"). Silence about an issue is not
   approval. Write only the approved ones, one at a time, reading each back
   as in step 7. If a write fails or the old text is not intact, stop and
   say so before going on.
8. **Report** which issues were updated, skipped and left, with links.

Each write notifies the people who follow the issue, so say how many issues
will be changed when you ask for approval.

## Kinds of issue

| Kind | What it delivers | What to write |
|---|---|---|
| **User-facing** | Something a reader can do that they couldn't before, or do better | A user story per reader |
| **Groundwork** | Something users don't see but that the rest rests on (infrastructure, refactor, API, data, CI, dependencies, security upkeep) | No user story. `Serves:` if there is a story, and "Impact on user" |
| **Test or validation** | Evidence that something works, or a list of what doesn't, before users meet it | Name the story whose path is tested. The "who" is the team doing the test, and the "so that" is what the test protects the user from |
| **Investigation or spike** | An answer to a question | The question, who needs the answer, and which decision it feeds. No user story |
| **Outside contribution** | A proposal or fix in someone else's project (a standard, a library, a tool) | What we asked for and of whom. "Impact on user" says what it would give users, and that it depends on being accepted. Once accepted, say what is left to do on our side |
| **Bug** | Something that should already work | No user story. "Impact on user": what they saw before the fix or, if it isn't fixed, what they run into now and what will work once it is. `Breaks:` only a story whose goal the bug stops |
| **Epic or umbrella** | A set of child issues towards one outcome | A story for the outcome, from its "Done when", or its parent's if it has none (say so). `Progress:` lists the children |

An issue can mix kinds. Name each part: `Kind: mixed: groundwork (renaming
packages), user-facing (the new name in the docs), outreach (telling
partners)`. A part that fits no row gets a plain name, like "outreach" here.
Write a story for each user-facing part, and "Impact on user" for the
rest.

An epic that is really a test (its outcome is that something is shown to
work) follows the "Test or validation" row for the story, and the epic row
for `Progress:`.

## Format

The reply has two parts. The first is the change to the ticket, and it must
stand out: it is what the user approves. The second is the reasoning, kept
short. Don't mix them.

**Part 1: the proposed change.** Only the text that would go on the ticket,
under a heading that says where it goes:

```
### Proposed for CLIM-123: a new section at the top of the description

> ## User story
>
> As a <reader name>, I want <goal>, so that <reason>.
>
> **Impact on user:** <one or two sentences>
>
> **What this changes**
>
> <2 to 4 sentences>
>
> Partly serves the user story: [<the story's goal in plain words>](<link>)
```

- **The heading follows the content.** With an "As a ..." line, one per
  reader, it is "User story". "Impact on user" is then a bold line below,
  and only when part of the issue is not covered by the story.
- Without a story of its own, the heading is "Impact on user", with the
  sentence straight under it and no "User story" heading:

  ```
  > ## Impact on user
  >
  > <one or two sentences>
  >
  > **What this changes**
  > ...
  ```

  Either heading counts as "already has the section".
- The last line starts with "Serves", "Partly serves" or "Breaks the user
  story". Use "Breaks" only when the bug stops what the story's goal
  describes, not when it hits a step before or beside it. When no story
  matches, write "Not covered yet by the team's
  [user stories](https://github.com/dhis2-chap/user-stories)." with the link,
  so that a reader of the ticket knows which stories are meant. Leave the
  line out for bugs, and for upkeep that no reader would ask for.
- Kind, progress, checks and open questions stay out of the ticket.

Under the quoted text, say in one line what else would be written: a
"Background" heading, a "Changes from the previous version" section and a
comment, when step 7 calls for them.

When the ticket already has such a section, show the change as a `diff`
block instead, so the user sees exactly what goes and what comes.

**Never print a story id in the ticket text.** Ids such as
`ocs-scheduled-climate-import` mean nothing to a reader and keep old names.
Use the story's goal in plain words as the link text, starting with its
reader ("a data manager imports daily temperature and precipitation into
DHIS2 on a schedule"), and link to the story's own lines, pinned to a commit
so the link can't drift to another story:
`https://github.com/dhis2-chap/user-stories/blob/<commit>/<file>.yaml#L<first>-L<last>`.
`curl -s https://api.github.com/repos/dhis2-chap/user-stories/commits/main`
gives the commit. The lines run from the story's `- id:` line to the line
before the next one, in the file at that commit.

**Part 2: why.** At most about eight bullets, one line each where possible:

```
### Why
- Kind: <kind>. Delivers: <one line; "Delivered:" if done>
- Progress: <done and left; umbrellas or partly done issues only>
- Existing story: <fits / partly fits / doesn't fit, and why>, or none on the issue
- Serves: <story id> (<status>, <need>, <importance>)   (one per story)
  Partly serves: <story id> (...): covers <x>, not <y>
  Breaks: <story id> (...)                              (bugs)
  or: No matching story. Nearest: <ids, not claimed>. Story idea: <reader> needs to <goal>
- Open questions: <what the sources don't say; terms not in terminology.yaml on one line>
- Check: <one line if nothing is wrong, else the problems>
```

Then ask where the change goes (step 6).

### Stories

- Write a user story only when it is honest for the kind.
- When the work serves two readers, write two short stories rather than one
  that blurs them.
- Use `Partly serves` when the issue adds to a story that is already
  `current`, or covers only part of it. `Serves` is for an issue without
  which the story would not hold.
- A story's `need` is `plausible` and its `importance` `secondary` when the
  YAML leaves them out. If the story's notes say it was observed with
  another product (the Climate App rather than GeoService, say), add that.
  Say in Part 2 when a story you cite is `plausible` (the team's assumption)
  or `proposed` (its author is unsure).
- When no story covers the issue, name the nearest without claiming them.
  Suggest a story idea only when the issue gives a reader and a goal; skip
  both "Nearest" and the idea for upkeep that no reader would ask for. If
  the parent epic states the user goal, the idea belongs to the epic: say
  so. Filing it is the "Story idea" issue form in user-stories, and only
  with the user's approval.
- If the issue says what the reader needs to have (a login, an operator
  role), check that the story's reader would have it, and if unsure, ask.

### Impact on user

Work without a story of its own usually still has a thread to what users
experience: pages and imports stay fast as the data grows, their data is
kept safe, the system gives clear errors when something fails, fixes reach
them sooner.

- **Say what users can do, or no longer run into, as concrete actions.** Not
  what the system can do. "A correction to the data can be undone" is about
  the system; "users can undo a bad update and go back to the earlier values,
  and check which version of the data a value was based on" is about users.
- **Don't promise what nobody has tried.** If the benefit follows from the
  work but the sources don't show it working, write "should": "other tools
  should be able to tell which column holds the value".
- Name the reader ("a data manager") when the issue does; otherwise "users"
  is fine.
- **Work that is on hold or not started** still has an impact once done.
  Write that, then when it applies: "Once this is done, users can ... The
  work is on hold until ..., so nothing changes yet."
- **If there is no real impact, say so:** "None: <one short reason>", for
  example that it only helps the team. Do this when the thread takes more
  than one step of reasoning, when it would overstate what this one issue
  does, or when the issue itself says users are not affected (a security
  alert that can't be reached, say). An honest "none" is better than an
  impact the reader can't recognise.
- A cost is an impact too: "implementers have to change their settings once
  when they upgrade".

### What this changes

- What is the situation today, what does this issue change, and for whom?
  Don't repeat the "Impact on user" line.
- When the issue is internal, present it as a step towards what users get,
  not as the benefit itself ("Before the training in January, the team tries
  the whole setup on Norway, where the right answers are known, and fixes
  what breaks"). When it only helps the team, say that.
- Use the past tense for what is done and the future for what is not, so that
  nobody reads a plan as something that works today. Leave out progress and
  planned dates, which soon go out of date: they belong in Part 2.
- An outside standard or tool may be named if it is explained in passing.
- Name countries, partners or dates only when the issue does.

### Open questions

- Sources that disagree (two dates, two names, a status) go here, not
  resolved by picking one.
- Old names in the source issue ("OCS") are worth one line if the text may
  go back into that issue's description.

## Sources

Read the user-stories repo from a local clone if there is one (often
`Supporting_repos/user-stories`; `git pull` it first), or else from GitHub
(the repo is public, so no login is needed):

```
curl -fsSL https://raw.githubusercontent.com/dhis2-chap/user-stories/main/readers.yaml
```

and the same for `terminology.yaml` and the story files (`modeling.yaml`,
`modeling-app.yaml`, `climate-data.yaml`, `cross-domain.yaml`; the repo's
`README.md` lists them). In a session with the chap-first-brain MCP server,
`chap_stories` and `chap_term` do the same lookups.

## Check

Before showing the draft, check:

- every part of the ticket text has a source, and what is inferred is listed
  in Part 2
- the reader is in `readers.yaml`, the story exists and its status is stated
  correctly (a `planned` story is not presented as something that works
  today)
- the link opens the right lines, and no story id is in the ticket text
- terms follow `terminology.yaml`
- the text describes what this issue delivers, not only the goal behind it
- the "so that" or the impact says what the thing is for, and comes from a
  source or from the user's answer
- nothing is called new that already exists, and no benefit is stated as a
  fact when nobody has tried it

If nothing looks wrong, say so in one line in Part 2.
