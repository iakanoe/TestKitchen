@AGENTS.md

In Claude Code, `/define` and `/deliver` run `playbooks/define.md` and `playbooks/deliver.md` (skills in `.claude/skills/`, reviewer in `.claude/agents/ticket-reviewer.md`, one ticket per subagent under `/deliver all` in `.claude/agents/ticket-deliverer.md`), and the guard hook `.claude/hooks/guard.py` enforces the merge and push rules.
