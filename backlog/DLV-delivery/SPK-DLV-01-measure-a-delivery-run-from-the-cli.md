---
id: SPK-DLV-01
type: spike
title: Measure a delivery run from the CLI
epic: EP-DLV
source_reqs: []
blocked_by: []
owner: Ianick Noejovich
assignee_type: human
status: ready
refined: 2026-12-01
---

## Goal

Find out how large the per-step base (the whole input of the first model call of a session) is from the plain `claude` CLI, compared with the figure reported for the Claude desktop app and with a lean CLI session, so that any advice on running delivery with fewer tools loaded rests on a measurement. The spike ends when "Done when" is met.

## Context

- The US-DLV-38 run (2026-11-26, desktop app) cost about 1.61M effective tokens, weighted with the pricing page's multipliers for Claude Opus 5.5 (cache reads 0.05×, 1-hour cache writes 2×, output 5×; first reported as 2.37M with a flat 0.1× read weight). Each of its 69 steps re-read a base of about 79k tokens, of which about 18.9k were loaded tool definitions, mostly the desktop app's own tools; the connector tools were deferred and cost little. The totals are recorded in the decision log; the 79k, 18.9k, and 69-step figures are recorded nowhere else in the repository (reported with the run, not re-measured).
- Documented on code.claude.com (mcp page, checked 2026-11-26): `--strict-mcp-config` loads only the servers passed with `--mcp-config`; `disableClaudeAiConnectors` turns off claude.ai connectors.
- Unmeasured: how large the per-step base is from the CLI.
- A step is one model call, as `tools/usage_report.py` counts them. The base is the whole input (cache reads, cache writes, and uncached input) of the first model call of the main session: the fixed prefix of system prompt, tool definitions, memory files, and the text the session starts with. The first call is the first assistant record of the main thread (not a subagent's record); its whole input is the sum of its input, cache-read, and cache-creation tokens. The reported desktop figure (about 79k per step) is taken to be the same quantity unless its transcript shows otherwise. Each subagent's first call has a base of its own and is listed separately. `tools/usage_report.py` computes a base of its own (the first call's input minus an estimate of the content seen so far) and does not print it, so the two are not the same quantity; this spike reads the base from the transcript by hand.
- Decided 2026-12-01 by Ianick Noejovich: the base is read by hand, and only the base is compared, since ticket size and workflow shape differ between the runs; the totals are context.
- A real delivery commits, pushes, and merges the ticket it takes, as delivery does; the owner picks which ready ticket to deliver.
- The desktop run is from before the skill, the playbooks, and `AGENTS.md` last changed, so its starting text differs from today's. The comparison with the desktop figure is indicative; the comparison between the default and the lean CLI session is the controlled one, since both start from the same text.

## Done when

- A ready ticket the owner picks is delivered from the plain `claude` CLI (interactive, not `-p`; no flags, the owner's default settings) with `/deliver <ID>` in one session, on Claude Opus 5.5 like the desktop baseline, and measured with `tools/usage_report.py`. Findings record its total, in context only, the main session's base, and each subagent's first-call input, as transcript line numbers and token counts only (no transcript text, no local paths). The base comes from the first call, so a stop in the middle of the run does not matter; if no ticket is ready, the spike waits.
- The desktop run's base is read from its transcript the same way, if the transcript is available; otherwise the figures in Context are marked "reported, not re-measured".
- One short session gives a lean base read the same way: interactive, on Claude Opus 5.5, in a throwaway clone of the project (never the working repository), with the same `/deliver <ID>` invocation (the same ticket ID if it is still ready there) and `--strict-mcp-config` and connectors off. It is interrupted as soon as its first model response ends, and nothing in any repository may change. The text the session starts with is then the same, so the difference is one bundle: the tools, and also the skills, agents, hooks, and servers that plugins and connectors add. Findings say so, and list what each run loaded (tools, skills, agents, and MCP servers), so the bundle can be broken down later. Findings record every flag, plugin, and MCP server loaded in each run, how connectors were turned off (the setting or flag, and where), both Claude Code versions, and where each version was read.
- Findings give the bases and their differences, with no threshold. The owner records in Findings whether a follow-up is filed; if so, a draft task is filed to document lean delivery runs in `template/CONTRIBUTING.md` (the root copy is an installed release and changes only through `init.py update`).

## Findings
