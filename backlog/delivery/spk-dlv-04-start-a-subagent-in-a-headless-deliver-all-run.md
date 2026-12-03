# Delivery record: spk-dlv-04-start-a-subagent-in-a-headless-deliver-all-run

- Branch: `spk-dlv-04-start-a-subagent-in-a-headless-deliver-all-run`
- Ticket: None
- Change request: #64

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Spike SPK-DLV-04: Start a subagent in a headless deliver all run.

## Plan

Run the spike's "Done when": build a throwaway project from this repository's current `template/`, run the pinned headless command once, record the evidence under Findings, and file the follow-ups the outcome calls for. Read-only on this repository apart from the ticket's Findings, the follow-up tickets, the epic's Open line, and a decision-log entry. The ticket was claimed as `either` (it was `human`) at the person's request, so an agent could run it. The agent's own headless run failed with "Not logged in", so the person ran the command in their terminal; the agent read the output.

## Gaps found

- The text in `template/CONTRIBUTING.md` and the `CHANGELOG.md` entry of TASK-DLV-03 that says the start was not verified is stale: TASK-DLV-07.
- The subagent's own host CLI and test-tool calls under `--allowedTools` are unverified, and 8 denials were seen in the run: SPK-DLV-06.

## Decisions

- SPK-DLV-04 is done: the subagent started in the headless run with no allow beyond the two `Bash(...)` entries; the run was made by the person, and `--max-turns` did not bound it (it counts the main agent's turns). Log: SPK-DLV-04 is delivered

## Platform changes

- None

## Test changes

None

## Review report

No code or tests changed; spike findings, new draft tickets, and a log entry only, so no review applies.

## Checks

`python3 scripts/backlog_check.py`: 0 errors. By hand: the stream-json output of the person's run was read; Findings quote what it showed (the subagent call, its first message, its closing report, and the 8 permission denials), with local paths removed.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
