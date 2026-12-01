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
- The base is the whole input of the first model call of a step: cache reads, cache writes, and uncached input. `tools/usage_report.py` computes a base internally but does not print it, so it is read from the transcript by hand. Decided 2026-12-01 by Ianick Noejovich: the base is read by hand and only the base is compared, since ticket size and workflow shape differ between the runs; the totals are context.
- A real delivery commits, pushes, and merges the ticket it takes, as delivery does; the owner picks which ready ticket to deliver.

## Done when

- A ready ticket the owner picks is delivered from the plain `claude` CLI with `/deliver <ID>` in one session, on Claude Opus 5.5 like the desktop baseline, and measured with `tools/usage_report.py`. Findings record its total, in context only, and its per-step base, with the transcript lines the base was read from.
- The desktop run's base is read from its transcript the same way, if the transcript is available; otherwise the figures in Context are marked "reported, not re-measured".
- One short session with `--strict-mcp-config` and connectors off, with no delivery, gives a lean base read the same way. Findings record every flag, plugin, and MCP server loaded in each run, both Claude Code versions, and where each version was read.
- Findings give the bases and their differences, with no threshold. The owner records in Findings whether a follow-up is filed; if so, a draft task is filed to document lean delivery runs in `template/CONTRIBUTING.md` (the root copy is an installed release and changes only through `init.py update`).

## Findings
