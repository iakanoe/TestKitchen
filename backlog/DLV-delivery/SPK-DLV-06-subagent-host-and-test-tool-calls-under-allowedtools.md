---
id: SPK-DLV-06
type: spike
title: Subagent host and test-tool calls under allowedTools
epic: EP-DLV
source_reqs: []
blocked_by: []
owner: Ianick Noejovich
assignee_type: human
status: ready
refined: 2026-12-03
---

## Goal

Find out whether a `ticket-deliverer` subagent in an unattended `/deliver all` run can make its own host CLI calls (`gh`: open a draft change request, edit its description, mark it ready, read checks and the head sha, and run the printed merge command) and run the project's test tools, under the parent's `--allowedTools`, and which of the host calls are denied. For the test tools, the run allows `Bash(python3 -m pytest *)` up front (SPK-DLV-04 saw the call denied without it), so it checks that this entry works, not that it is required. The spike ends when "Done when" is met.

## Context

- SPK-DLV-04 (2026-12-03) showed the subagent starts under `--allowedTools "Bash(git *)" "Bash(python3 scripts/*)"` with `--permission-mode acceptEdits`, on a `host: manual` project. Plain `git` and `python3 scripts/*` calls passed in the subagent, including the branch push, `gate red`, `check`, `record`, and `gate pr`.
- It also saw 8 denials in the subagents: a command chain with a part outside the allowed patterns, `python3 -m pytest …` (not allowed), a redirection to a path outside the working directories, `sed -i`, and a push with `2>&1 | tail -3` (refused by the guard too). The subagents adapted with single commands and the Edit and Write tools. Most of these were command shapes, not missing tools. Whether the playbook's own host commands pass is not known: SPK-DLV-04 used `host: manual`.
- `--max-turns` counts only the main agent's turns, so it cannot end a run after the first subagent returns. This spike bounds the run another way (see "Done when").
- Decided by the person on 2026-12-03 (at refinement): the host is a fake `gh` on `PATH`, because the permission rules match the command text, so a fake answers whether the commands pass without touching a real repository or needing a token; and the autonomy level is `merge`, so the subagent reaches the printed merge command. A real host is out of scope: a pass here does not show real host behavior, and a follow-up is filed if wanted.
- The merge gate (`deliver.py gate merge`, which the guard runs before the merge command) reads `gh pr view <n> --json …`, requires its head sha to equal the checkout's real `HEAD`, and compares the description with the committed record. A rule file written beforehand cannot hold those, so the fake for this run answers `pr view` from the live state (see "Done when"). If the gate still refuses, the merge call is recorded as refused by the guard, which says nothing about the permission rules.
- The run needs a person's login and terminal (an agent's own headless session was "Not logged in" in SPK-DLV-04), so the ticket is `human`.
- `ticket-deliverer` is in the repository's unreleased work, so the run installs from the current `template/`.

## Done when

- **Setup.** The run is in a throwaway project installed from this repository's current `template/` with the Claude files, `host: github` and `autonomy: merge` in `kitchen.yml`, a local bare repository as `origin`, pytest installed, and `kitchen.yml` pinning the test command `python3 -m pytest -q --junitxml={report}`. It holds one ready story with an owner, a `refined:` date, `assignee_type: either`, and one criterion a pytest test can prove, so `deliver.py next` names it. Before the run, Findings confirm that `.claude/agents/ticket-deliverer.md` and `.claude/hooks/guard.py` are present.
- **The fake host.** A `gh` wrapper is first on `PATH` (kept in the throwaway project, outside this repository). It logs every call and answers the GitHub commands of `playbooks/deliver.md` "Host commands": create a draft change request, find its number, edit the description, mark it ready, `pr checks`, the head sha, `pr view --json …` (answered from the live state: the checkout's real `HEAD`, the committed delivery record's body, state `OPEN`, checks passing, the branch name), `pr merge`, the merge commit, `run list`, `run watch`, and `pr comment`. A call it does not answer exits 97 and is recorded as failed for another reason.
- **Command and bound.** The first run is `timeout 900 claude -p "/deliver all" --permission-mode acceptEdits --max-budget-usd 3 --output-format stream-json --verbose --allowedTools` followed by `Bash(git *)`, `Bash(python3 scripts/*)`, `Bash(gh *)`, and `Bash(python3 -m pytest *)`. It ends at 900 seconds or 3 US dollars, or when the main agent finishes. Findings quote the exact command and record the Claude Code version and every settings source in effect (user, project, and managed permission rules, and whether a managed default mode was overridden by `--permission-mode`).
- **Evidence.** For each host call and each test-tool call the subagent made, Findings show the command and one outcome: passed; denied for permissions (the harness's own denial); refused by the guard (its reasons quoted); failed for another reason (quoted); or never attempted (and why). A call never attempted is not a pass. A test-tool call is a direct invocation of `python3 -m pytest` by the subagent; `deliver.py check` and `gate red` run tests through `python3 scripts/*` and do not count. If no subagent makes a direct test-tool call, Findings say the test-tool question is unanswered and a follow-up is filed. The evidence is the relevant lines of the stream-json output with the subagent's `parent_tool_use_id`, with no tokens, secrets, or local paths.
- **After a denial.** A call denied because it is a command shape (a chain, a redirection, `sed -i`, a `2>&1` pipe) is recorded as having no working `--allowedTools` entry. For a call denied because no entry matched, Findings name the narrowest entry that makes it pass, tried in a further run with the same bound and the same evidence; at most two further runs. If the first run never attempts the host calls, the spike ends with Findings saying so and a follow-up filed. Findings also say whether `Bash(gh *)`, the entry `CONTRIBUTING.md` lists, matches destructive `gh` calls (for example `gh repo delete`) and what then holds them back, read from the pattern and from the guard's own tests: Findings name the nearest tests and say plainly if none covers `gh repo delete`, and a draft task is filed if that gap matters.
- **Follow-ups.** A draft follow-up (DEC, SPK, or task) is filed for each denial with no working entry and for each failure that has a cause to fix. A guard refusal of a call the playbook prescribes (its "Host commands" table) is such a failure; a guard refusal of a call outside the playbook is only recorded. Whatever the outcome, a draft task is filed to correct the unattended sentence in `template/CONTRIBUTING.md` (host calls and test tools; the root copy changes only through `init.py update`), with `blocked_by: [TASK-DLV-07]` because both edit that bullet.

## Findings
