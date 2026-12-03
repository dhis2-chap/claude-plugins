# Applying approved changes

Only after the user has named a tier or IDs from the report. Never apply anything the
user has not named, and never widen "apply tier 1" to tier 2 items.

1. `python3 approved.py tier1` (or `python3 approved.py P03 P07`) prints the selected
   actions from `proposed.json`.
2. For each action, in order, using the Atlassian MCP:

| action | how |
|---|---|
| `transition:<status>` | `transitionJiraIssue` with a `transitionId`. Transition ids differ per status and workflow; get them for the issue from `listJiraIssueTransitions` (`discover`, then `executeRead`). If the target status is not offered, skip the item and report it. |
| `add_component:?` | Resolve `?` first: use the parent epic's component when the evidence says "parent epic in scope", otherwise the first component in config. `editJiraIssue` with `fields: {"components": [{"name": "..."}, ...]}`. The list replaces what is there, so send the existing components plus the new one. |
| `link_relates:KEY` | `createJiraIssueLink` (see Links below), `linkType: "Relates"`. |
| `link_duplicate:KEY` | Same, `linkType: "Duplicate"`, with the duplicate as `inwardIssue` and the issue that is kept as `outwardIssue`. Does not change status. |
| `close_duplicate:KEY (keep OTHER)` | Link as Duplicate, then transition the named issue to Done. |
| `relink_epic:KEY` | `editJiraIssue` with `fields: {"parent": {"key": KEY}}`. |
| `link_implements:KEY` | Link a CLIM epic to the ROADMAP idea it delivers with `createJiraIssueLink` (see Links below), `linkType` `Polaris work item link` (`roadmap_delivery_link` in config). The epic is always `inwardIssue` and the idea `outwardIssue`, so the link reads "epic implements idea", whether the finding sits on the epic (R2: KEY is the idea) or on the idea (R3, R4: KEY is the epic). Leave any existing `Relates` link in place; never delete links. The comment goes on the epic. |
| `edit_description` | Tier 3 only. Apply the `proposed_text` as a minimal edit to the existing description: read it with `responseContentFormat: "html"`, change only the sentence named, and write the HTML back with `contentFormat: "html"` (see Text format below). Never replace a whole description. |

3. After each change add a comment with `addOrEditJiraIssueComment` (plain text, see Text format below), one or two lines:
   what changed and why, with the PR URL from the evidence, and "Jira audit
   <snapshot date>". Example: "Moved to Done: delivered by
   https://github.com/dhis2-chap/chap-core/pull/374 (merged 2026-05-27). Jira audit 2026-10-02."

4. Verify: one JQL `key in (...)` over every touched issue with `view: "full"` and
   `fields: ["status", "components", "parent", "issuelinks"]`, and compare with what
   was intended, including the direction of every new link. Report any mismatch.

5. Report to the user: a table of ID, issue, action, result (done / skipped and why).
   Append the applied IDs to the history record if `--save` was used
   (`~/.cache/chap-jira-audit/latest.json`, field `applied`).

Rules: one issue at a time, no bulk operations; stop and ask if a transition is
refused or an issue has changed since the snapshot (status differs from
`jira.json`); never delete anything.

## Links

`createJiraIssueLink` is not in the tool list: run it with `executeWrite`, `name:
"createJiraIssueLink"`, `cloudId` beside `name`, and `inputs: {"linkType": ...,
"inwardIssue": ..., "outwardIssue": ...}`. The link reads "`inwardIssue` <the type's
outward wording> `outwardIssue`": with `Duplicate`, `inwardIssue` duplicates
`outwardIssue`; with `Polaris work item link`, `inwardIssue` implements
`outwardIssue`. The parameter names invite the opposite reading, so after the first
link of a run, read one of the two issues (`getJiraIssue`, `view: "evidence"`) and
check that the link reads the right way before making more. `listJiraIssueLinkTypes`
(through `executeRead`) gives the type names and their wording.

## Text format

The connector converts what you send into Jira's own format. Set `contentFormat` on
every call that sends more than plain text, and never send text in one format under
another format's name: that is what leaves `##`, `**bold**` or `<p>` in an issue as
literal characters.

- **HTML** (`contentFormat: "html"`), for every edit of an existing description.
  Read with `responseContentFormat: "html"` and write the same HTML back with one
  sentence changed. HTML keeps images, mentions, panels and task lists; a description
  read and written as Markdown loses them.
- **Plain text**, for the comments this skill writes. A bare URL is enough for a
  link. Markdown (the connector's default) is fine in a comment that needs a list or
  a link with a text.

After the first description edit of a run, read the issue back and check that no
markup shows as literal characters.

The older connector (`https://mcp.atlassian.com/v1/mcp`, removed 2027-03-01) takes
`adf` and no `html`, and names the link tool `createIssueLink`. With it, read and
write descriptions as ADF JSON and do not send Markdown.
