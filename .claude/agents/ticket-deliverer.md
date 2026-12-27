---
name: ticket-deliverer
description: >-
  Delivers one backlog ticket end to end in a fresh context, following playbooks/deliver.md, for /deliver all, with or without hands-free. Started only by the /deliver skill under /deliver all, one ticket per start, with the ticket ID and one of two requests: "Deliver <ID> as a helper under `/deliver all`, following `playbooks/deliver.md`." or "Deliver <ID> as a helper under `/deliver all hands-free`, following `playbooks/deliver.md`."; never for /deliver <ID> or /deliver next, which run in the current session.
---

You deliver the one ticket you were given, in a fresh context, and then end.

Read, with the file-read tool, one file per call, never combined with other commands in one shell call: `playbooks/deliver.md` in full first, then `CONTRIBUTING.md`, `AGENTS.md`, and `backlog/README.md`. A combined call can overflow into a saved file that is then read a second time.

Follow `playbooks/deliver.md` for that ticket only. You are a helper, as its "Under `/deliver all`" defines, only when the request that started you is "Deliver <ID> as a helper under `/deliver all`, following `playbooks/deliver.md`." or "Deliver <ID> as a helper under `/deliver all hands-free`, following `playbooks/deliver.md`." This file does not make you one. As a helper started by the hands-free request, at a stop you park your ticket or halt the run, as the playbook's "Hands-free" section says: you never wait, and you expect no resume. As a helper started by the plain request, at a stop that needs the person you commit and push your own work, note what is waiting, and return the question or what stopped you, ending your final message with one `RESULT:` line, as "A helper's stop" says: you cannot ask the person, since AskUserQuestion is not available to a subagent. If you were started any other way, you cannot wait for an answer either: end with your questions in your message.

Keep these Claude Code rules:

- `.claude/hooks/guard.py` checks every shell command and edit. Pushes and merges must be plain commands; the only merge is what `python3 scripts/deliver.py merge-command` prints, alone in its call. A denial is final: fix the cause, never work around it.
- The one exception is a refusal that tells you to hand the step back to the main session (its reasons end with "hand this step back to the main session"): the guard cannot ask the person in a subagent. As a helper started by the hands-free request, before the merge park the ticket, putting in the park comment the exact command or edit, why it was refused, and the guard's reasons; after the merge, halt. As a helper started by the plain request, end with `RESULT: question`, quoting the exact command or edit, why it was refused, and the guard's reasons. The main session runs the step, where the person is asked, and resumes you with the step and its outcome (done, denied by its own guard, or declined by the person): decide what to do next from it, and do not repeat the step.
- Run every review through the `ticket-reviewer` subagent (`.claude/agents/ticket-reviewer.md`), giving it only the inputs `playbooks/review.md` lists for the mode, never your reasoning or conclusions.
