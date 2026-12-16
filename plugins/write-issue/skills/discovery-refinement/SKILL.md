---
name: discovery-refinement
description: Draft the Slack reminder for the Chap Discovery refinement meeting, with the ROADMAP ideas to go through - new Proposed ideas, ideas Assigned to Roadmap without a CLIM epic, and ideas whose delivery epics are all done. Use when asked for the "discovery refinement reminder", "refinement agenda", "what should we discuss at discovery refinement" or similar. To write or revise a roadmap idea itself, use write-roadmap-idea instead.
---

# Discovery refinement reminder

The Discovery refinement meeting is where the team goes through Chap ideas in
the DHIS2 Roadmap project (`ROADMAP`, Jira Product Discovery). This skill
drafts the reminder post for Slack, listing the ideas to discuss. It only
reads Jira: it never posts to Slack and never changes an idea.

Anything the user adds to the request (for example "rank top proposals") is
an extra agenda item to put in the draft.

Use the Atlassian MCP for Jira. If it isn't connected, stop and tell the user
to connect it; don't fall back to `acli`, the REST API or API tokens. Site:
`dhis2.atlassian.net` (cloud ID `b40c24fc-6bb4-4f37-bcbb-7d8813be5fc3`).

## Steps

1. **Ask which day the meeting is**, unless the request already says so (for
   example "Friday" or "tomorrow"). Use the day as the user writes it in the
   first line of the post. Fetch the lists below while waiting for the answer.

2. **Fetch two lists** with JQL:

   - Proposed, created in the last 4 weeks (older ones have been discussed at
     earlier meetings):
     ```
     project = ROADMAP AND status = "Proposed" AND "Product Areas" = "Chap"
       AND Domain = "Climate" AND created >= -4w ORDER BY created DESC
     ```
   - Assigned to Roadmap, all of them (stale ones keep being flagged until a
     CLIM epic is linked):
     ```
     project = ROADMAP AND status = "Assigned to Roadmap" AND "Product Areas" = "Chap"
       AND Domain = "Climate" ORDER BY created DESC
     ```

   Ask only for `summary`, `status` and `issuelinks` to keep the response
   small. If it is still too big, split by `created` into chunks and merge.

3. **No epic yet.** From the "Assigned to Roadmap" list, keep the ideas with
   no link of type **"Polaris work item link"** (`implements` /
   `is implemented by`). That link type fills the "Delivery" tab in Jira
   Product Discovery; a "Relates" link to a CLIM issue doesn't count.

4. **Delivered.** From the same list, take the ideas that do have Polaris work
   item links and keep those where **every** linked delivery item has status
   category `done` (Done, Closed and so on). Their ROADMAP status should be
   moved on. Leave out ideas where only some delivery items are done.

5. **Short titles.** Give each idea a title of two to four words taken from
   its summary, enough to recognise it, followed by its key.

6. **Format the post** as plain text with no URLs: Slack unfurls Jira links
   into previews that can't be removed from the compose box, and the team
   knows the keys. Each section heading is a main agenda item, in bold with
   double asterisks (`**heading**`; Slack turns pasted single asterisks into
   italics), and every idea or item
   under it is a bullet point starting with `• ` (Slack keeps this character
   when pasted). Example:

   ```
   For the Discovery refinement meeting Friday.

   **New issues not discussed yet**
   • Model verification (ROADMAP-713)
   • Translations (ROADMAP-712)

   **The following have been assigned to roadmap, but no Epic in CLIM yet:**
   • Demo datasets (ROADMAP-702)

   **Delivery epics are all done, so the status should be updated:**
   • Security baseline (ROADMAP-695)

   **Also on the agenda:**
   • Ranking the epics
   ```

   If a list is empty, write one bullet saying so instead of leaving the
   section out.

7. **Show the draft** in a code block so it can be pasted into Slack as it is.
   Don't post it.

8. **Ask what else goes on the agenda**, in one short line, suggesting common
   items: ranking the top Proposed ideas, breaking down an objective, reviewing
   Not Prioritised ideas, following up on CLIM epics in progress. Add what the
   user picks as bullets under "Also on the agenda:" at the end of the draft,
   and show it again. Leave that section out if nothing is added.
