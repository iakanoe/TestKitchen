---
id: SPK-DLV-01
type: spike
title: Measure a delivery run from the CLI
epic: EP-DLV
source_reqs: []
blocked_by: []
owner: Ianick Noejovich
assignee_type: human
status: draft
---

## Goal

Find out how much a delivery run costs per step from the plain `claude` CLI, compared with the Claude desktop app, so that any advice on running delivery with fewer tools loaded rests on a measurement. The spike ends when "Done when" is met.

## Context

- The US-DLV-38 run (2026-11-26, desktop app) cost about 1.61M effective tokens, weighted with the pricing page's multipliers for Claude Opus 5.5 (cache reads 0.05×, 1-hour cache writes 2×, output 5×; first reported as 2.37M with a flat 0.1× read weight). Each of its 69 steps re-read a base of about 79k tokens, of which about 18.9k were loaded tool definitions, mostly the desktop app's own tools; the connector tools were deferred and cost little. The totals are recorded in the decision log; the 79k, 18.9k, and 69-step figures are recorded nowhere else in the repository (reported with the run, not re-measured).
- Documented on code.claude.com (mcp page, checked 2026-11-26): `--strict-mcp-config` loads only the servers passed with `--mcp-config`; `disableClaudeAiConnectors` turns off claude.ai connectors.
- Unmeasured: how large the per-step base is from the CLI.
- A step is one model call, as `tools/usage_report.py` counts them. The base is the whole input (cache reads, cache writes, and uncached input) of the first model call of the main session: the fixed prefix of system prompt, tool definitions, memory files, and the text the session starts with. Each subagent's first call has a base of its own and is listed separately. `tools/usage_report.py` computes a base of its own (the first call's input minus an estimate of the content seen so far) and does not print it, so the two are not the same quantity; this spike reads the base from the transcript by hand.
- Decided 2026-12-01 by Ianick Noejovich: the base is read by hand, and only the base is compared, since ticket size and workflow shape differ between the runs; the totals are context.
- A real delivery commits, pushes, and merges the ticket it takes, as delivery does; the owner picks which ready ticket to deliver.

## Done when

- A ready ticket the owner picks is delivered from the plain `claude` CLI (no flags, the owner's default settings) with `/deliver <ID>` in one session, on Claude Opus 5.5 like the desktop baseline, and measured with `tools/usage_report.py`. Findings record its total, in context only, the main session's base, and each subagent's first-call input, as transcript line numbers and token counts only (no transcript text, no local paths). The base comes from the first call, so a stop in the middle of the run does not matter; if no ticket is ready, the spike waits.
- The desktop run's base is read from its transcript the same way, if the transcript is available; otherwise the figures in Context are marked "reported, not re-measured".
- One short session gives a lean base read the same way: the same `/deliver <ID>` invocation with `--strict-mcp-config` and connectors off, stopped after its first model call, so the text the session starts with is the same and the difference comes from the tools, plugins, and connectors. Findings record every flag, plugin, and MCP server loaded in each run, how connectors were turned off (the setting or flag, and where), both Claude Code versions, and where each version was read.
- Findings give the bases and their differences, with no threshold. The owner records in Findings whether a follow-up is filed; if so, a draft task is filed to document lean delivery runs in `template/CONTRIBUTING.md` (the root copy is an installed release and changes only through `init.py update`).

## Findings
