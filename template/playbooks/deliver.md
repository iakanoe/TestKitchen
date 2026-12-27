# Deliver

How a ticket goes from `ready` to merged and verified. This playbook is the single source of the delivery process: any AI agent or person follows it as written. In Claude Code, `/deliver` runs it; other agents are asked to follow this file. `CONTRIBUTING.md` explains why the process looks like this and what enforces it; `backlog/README.md` holds the ticket rules; `playbooks/review.md` is the reviewer's brief; `playbooks/define.md` is where tickets come from.

The person running you wants you to work without stopping. Stop only for the reasons in "Stop and ask". In every other case, decide, record the decision, and keep going.

## Ground rules

- **Facts come from files and scripts, never from memory.** Before you state a criterion, a requirement, a ticket status, or a check result, read it from `scripts/deliver.py`, the file, or a command's output in this session. If you didn't read it, you don't know it.
- **Quote, don't paraphrase,** when a criterion's or requirement's text matters to a choice. Paraphrase drifts, and the drift becomes the spec.
- **A gate's FAIL is final.** Fix the cause and rerun the gate. Never reword, skip, or work around a gate: the gates are the only part of the process that does not depend on anyone's judgment.
- **Agents never decide.** Choosing a DEC's option, changing a criterion, changing anything under `docs/`, and changing platform settings need a person. Code that meets an open DEC fails closed (it refuses, or does the least, until the DEC is decided).
- **Check open decisions before deciding yourself.** In every variant (hotfix stories, spikes, decisions, and other changes included) and at any step, before you decide yourself an item of the kind step 3's "You decide, then log" lists (plumbing, names, the wording of required texts, limits an ADR leaves open), check the open DECs (every DEC that is not `done` or `deferred`). An item that matches an open DEC's option, or otherwise answers an open DEC's question, is not yours to decide: found after step 3, or in a variant that skips step 3, it is a stop under "Stop and ask"; found before or during step 3, it goes into step 3's questions round. Deciding it in passing would settle the DEC without the person seeing it.
- **Nothing stays only in chat.** Every gap is filed as a ticket, every decision and platform change gets a decision-log entry, and the change request lists them all. Chat is gone after the session; the repository is what the next reader has.
- **Permission.** Running this playbook is the request to commit, push, open the change request, and (with autonomy `merge`) merge on green, for the ticket it works on. It is not permission for anything in "Stop and ask".
- **One checkout.** Work in this checkout, on the ticket's own branch. Never create another folder or worktree for the work, and never switch away from uncommitted or unmerged work: the gates read this checkout, and another checkout may hold someone's work in progress. The one exception: when any ticket (a story, task, spike, decision, or other change) stops at "ready to merge" (step 12), under any autonomy level or on the manual host, with or without `/deliver all`, switch to the up-to-date default branch before the next ticket starts. The ticket's branch is committed and pushed by then, and a person merges it later from their own checkout. A helper (see "Under `/deliver all`") switches after it has reported the change request, its head sha, and the gate result, and before it writes its `RESULT:` line. A ticket that stops for a question is not at "ready to merge": its agent stays on the branch.
- **Where rules live.** Ticket format and readiness: `backlog/README.md`. Project coding rules: the `## This project` section of `AGENTS.md`. If they disagree with this playbook, they win, and the disagreement is a gap to file.

## Commands

| Command (Claude Code) | Other agents: ask for | Does |
| --- | --- | --- |
| `/deliver <ID>` | "Deliver US-PAY-03 following `playbooks/deliver.md`." | Delivers that ticket: a story or task through the 14 steps, a spike or DEC through its variant below. An epic is not delivered; its tickets are. |
| `/deliver next` (or no argument) | "Deliver the next ticket following `playbooks/deliver.md`." | Runs `deliver.py next` and delivers the ticket it names. |
| `/deliver all` | "Deliver tickets until none is ready, following `playbooks/deliver.md`." | Repeats `next` until nothing is ready and the hand-off to define leaves nothing to do, or a question needs a person, delivering each ticket in a fresh context where the agent can start one (see "Under `/deliver all`"). Ends by printing `python3 scripts/deliver.py status`. |
| `/deliver all hands-free` | "Deliver tickets hands-free, following the "Hands-free" section of `playbooks/deliver.md`." | As `/deliver all`, for a person who is away: a stop that needs the person parks the ticket and the run goes on, except the stops that end the run (see "Hands-free"). |

Keep a list of the steps for the current ticket and tick them off as you go.

## Picking

`<remote>` in the commands below and in the steps is the `remote` of `kitchen.yml`, and `origin` when the key is not set (CONF-R30).

```bash
git fetch <remote>
python3 scripts/deliver.py next
```

- `NEXT <ID> …` names the ticket to take and its branch. Take it.
- `READY <ID> …` lines are the other ready tickets, in order; `WAIT <ID>: <why>` lines say why each remaining ticket waits (an unfinished blocker, assigned to a person, its branch already taken).
- The order is fixed by the script: release slice (when releases are on), effective priority, how many unfinished tickets each one unblocks, owned by the person running it, then ID. Never pick by your own judgment over the script's order. If you think the order is wrong, say so and ask.
- `NEXT none …` means nothing is ready: hand off to define (next section).

## When nothing is ready: hand off to define

When `deliver.py next` prints `NEXT none`, it also prints what would unblock work:

1. **`DECIDE <DEC>` lines,** the DECs blocking waiting tickets, most-blocking first. Run a decision round for each, in that order, one at a time: the decision format and the apply checklist in `playbooks/define.md`, delivered as in "Decisions (DEC)" below.
2. **`REFINE <ID>` lines,** the draft tickets, in the same order. Run `playbooks/define.md` mode `refine` on each until it is `ready` and refined (an owner, every open question answered, the reviewer's ticket mode passed).
3. **Neither** (`NEXT none: nothing is ready or waiting; run /define to plan more work`): ask the person "What should we build next?" and continue in `playbooks/define.md` (mode `change`, or `new` for a new product).

With `/deliver all`, once a decision or refinement has reached the default branch, run `deliver.py next` again; as soon as it names a ticket, resume delivering.

**Headless** (no person to ask, for example an unattended run): never decide, never mark a ticket ready. Print a decision brief in the decision format of `playbooks/define.md` for each `DECIDE` line, then the `REFINE` list with what each draft lacks, and stop.

## Under `/deliver all`

Each ticket is delivered in a fresh context where the agent can start one (a subagent or a new session), so one ticket's reading, diffs, and test output never carry into the next: the next ticket learns what earlier ones did from the repository only. An agent that cannot start a fresh context delivers the tickets one after another in the same session, taking "Picking" and step 14.4 as its loop.

### The main context

The agent that runs `/deliver all` is the main context. It does the picking ("Picking"), the hand-off to define, and the closing status itself. It delivers each ticket, one at a time, by starting a helper in a fresh context and waiting for the helper to end before it starts another. It gives the helper only:

- the ticket ID;
- this request, word for word: "Deliver <ID> as a helper under `/deliver all`, following `playbooks/deliver.md`.";
- when it resumes the helper after a stop, each question the helper returned with the person's answer (for a step the helper handed back, what became of that step).

Never give it anything from earlier tickets. When a helper ends, read the `RESULT:` line that ends its final message:

- `RESULT: finished` or `RESULT: ready to merge`: pick the next ticket with `python3 scripts/deliver.py next`. `NEXT none` leads to the hand-off to define and, when that leaves nothing to do, the closing status. A `next` that fails stops the run with the script's own message.
- `RESULT: question`: ask the person what the helper returned, in one round as "Stop and ask" says (an open DEC gets its full decision round, presented from the helper's decision brief), and pass the answers back to the same helper, which continues from its stop. Headless, print what the helper returned and stop.
- Stop `/deliver all`, with a report of what the helper returned, when the helper cannot be resumed, when its `RESULT:` line is missing or says anything else, or when `next` names the ticket just delivered again.

### A helper

An agent is a helper only when the request that started it says so: "Deliver <ID> as a helper under `/deliver all`, following `playbooks/deliver.md`." Any other agent, including one a person asks to "deliver <ID> following `playbooks/deliver.md`", is not a helper: it stops, asks, and waits as the rest of this playbook says.

A helper delivers the one ticket it was given and ends. It follows this playbook for that ticket only: it does not return to "Picking" (step 14.4), pick another ticket, or run the hand-off to define; the main context does those. Its final message ends with one `RESULT:` line (see below).

### A helper's stop

Only a helper does what follows; every other agent stops, asks, and waits. At any stop under "Stop and ask" (a question, an approval when supervised, or any other stop that needs the person, such as a gate that keeps failing or a failed CI run or deploy at step 12 or 13), a helper does not wait. It:

1. Commits and pushes only its own work on its ticket's branch, from step 5 on. A stop before the freeze commit leaves the test files uncommitted (the freeze is one commit) and commits no code. From the freeze on, tests are committed with the code, as steps 7 to 9 say. Before step 5 there is no branch to push: the question carries the plan text, if a plan exists.
2. Notes what is waiting in the draft change request once it exists, as a comment (see "Host commands"), never by editing the description, which has to keep matching the delivery record. On the manual host the pushed branch is the claim and the returned question is the note.
3. Returns the question (for an open DEC, its decision brief), or a description of what stopped it, to the context that started it, instead of waiting.
4. Ends its final message with one line, the last, which the main context reads:
   - `RESULT: finished`: the ticket is closed as this playbook says for its type.
   - `RESULT: ready to merge`: it stopped at "ready to merge" as the autonomy level or the manual host requires.
   - `RESULT: question`: it stopped for the person; the message above the line holds the question or what stopped it.

A helper that stops with `RESULT: question` stays on its ticket's branch, so that it can be resumed. A helper's step 14 is 14.1 to 14.3, then its `RESULT:` line.

### Hands-free

`/deliver all hands-free` runs `/deliver all` for a person who is away: a stop that needs the person parks the ticket and the run goes on, except the stops that end the run. Other agents are asked to follow this "Hands-free" section by name. `hands-free` follows `all` only: it does not go with a ticket ID or `next`. Being headless alone does not start the mode.

**Where this section differs from the rest of this playbook, this section wins.** It overrides these:

- an agent that cannot start a fresh context does not deliver the tickets in its own session ("Under `/deliver all`");
- the main context does not ask the person after `RESULT: question`, and a helper that cannot be resumed does not end the run, because no helper is resumed ("The main context");
- a helper that stops for a question does not stay on its ticket's branch to be resumed ("One checkout", "A helper's stop"), it returns to the default branch with its work unmerged ("Never"), and its stop is not returned for the person to answer ("Stop and ask"): it parks the ticket or halts the run;
- a helper's stop is handled by "A helper's stop under hands-free", not by steps 1 to 3 of "A helper's stop", and its `RESULT:` line may also be `RESULT: halt`;
- a run with nothing ready does not ask what to build next, run the hand-off to define, or print decision briefs when headless ("When nothing is ready");
- the run does not end because a question needs a person (`/deliver all` in "Commands").

#### The request that starts a helper

"Deliver <ID> as a helper under `/deliver all hands-free`, following `playbooks/deliver.md`."

This request starts a helper, and everything this playbook says of a helper applies to it except what this section overrides. Only an agent started by this request parks. A helper started by the plain request returns its stop and awaits its resume, and any other agent stops, asks, and waits, as the rest of this playbook says.

#### A helper's stop under hands-free

A helper started by the hands-free request never waits for an answer. At each stop under "Stop and ask" it either halts the run or parks its ticket.

**Halt** in these cases:

- at step 1, the checkout has uncommitted changes or is on a branch whose work isn't merged (commit nothing), or `git pull --ff-only` fails;
- any stop after the merge: a failed CI run or deploy, broken behavior, a step the guard handed back, or anything else. The work is merged, so there is nothing to park;
- a park cannot be completed: for example the push is refused, the host cannot be reached, the comment cannot be written, the commit is rejected, or the return to the default branch fails. A ticket whose state was not saved is not parked.

To halt, leave the checkout where it is, and end the final message with the ticket ID and what stopped it, then, as the last line, `RESULT: halt`.

**Park** every other stop on the ticket's own work before the merge, every other stop at step 1 included (a step the guard hands back before the merge is one). The park replaces steps 1 and 2 of "A helper's stop", so a stop before the freeze commit commits the test files too, and the final message in item 4 below takes the place of step 3's return of the question.

1. **Claim first,** when the stop is before step 5. If the stop came before step 1 created the branch, create it from the up-to-date default branch. Then set `status: in-progress`, commit `chore: start <ID>`, push, and open a draft change request whose description is the `pr-body` skeleton with the plan so far. A claim that stopped half-way is finished, not repeated.
2. **Keep the ticket in progress:** if a step had already set it to `done`, set it back to `status: in-progress`, since a parked ticket is not finished. Then **commit** everything uncommitted that git does not ignore as `wip: <ID> parked`, making no commit when nothing changed, and push the branch.
3. **Comment** on the change request (see "Host commands"), which stays as it is: a draft until step 11 marks it ready. Do not edit its description. The comment's first line is `PARKED: <one-line reason>`, and from line 2 it holds the full question (a decision brief in the DEC format when the stop is a choice) or what stopped the ticket. Write the comment's file outside the repository or in a git-ignored path, so the checkout stays clean.
4. **Return** to the default branch with `git switch <default>`, then `git pull --ff-only <remote> <default>` (a failure of either is a halt). Then end the final message with the ticket ID and the `PARKED:` line and, as the last line, `RESULT: question`.

A park changes no file on the default branch.

#### Freeing a parked ticket

No agent continues a parked ticket. A person frees it:

1. Answer what it holds: a decision through `/define` (`playbooks/define.md`), a clarified ticket, or a gap.
2. Close its change request.
3. Delete its pushed branch, and its local copy if there is one.

`deliver.py next` then names the ticket again, and a delivery starts it over.

#### The main context under hands-free

**Before anything else,** refuse to start in either of these cases, saying each reason that applies:

- `host: manual` in `kitchen.yml`: a park needs a change request to hold its comment;
- `autonomy: supervised`: every ticket would stop for approval and be parked.

The main context never decides, never refines, never marks a ticket ready, and never runs the hand-off to define.

**Before each `deliver.py next` call, the first included,** check that the checkout is on the default branch with nothing uncommitted, then run the pull below, with the `remote` of `kitchen.yml` for `<remote>` (`origin` when the key is not set). If the check or the pull fails, end the run with a report, which does not print `deliver.py status`.

```bash
git pull --ff-only <remote> <default>
```

Give each helper the ticket ID and the request above, and nothing else. When it ends, read its `RESULT:` line:

- `RESULT: finished`, `RESULT: ready to merge`, or `RESULT: question`: take the next ticket from `deliver.py next`. After `RESULT: question`, ask no one.
- `RESULT: halt`, a missing line, or any other line: end the run.

The run also ends when a helper cannot be started (an agent that cannot start a fresh context included), when `next` fails, and when `next` names the ticket just delivered again. A run that ends in any of these ways reports the ticket, when there is one, and what stopped the run, including what the helper returned. That report does not print `deliver.py status`.

**When nothing is ready** (`NEXT none`), print these, in this order:

1. `python3 scripts/deliver.py status`;
2. the `DECIDE` and `REFINE` lines `next` printed (none, when it printed none);
3. the tickets this run parked, from what the helpers returned;
4. any `RELEASE` line `next` printed. Never start `/release`.

The mode's own end is `NEXT none`. The caller bounds the run with a budget and a timeout; a run the caller cuts off is not handled specially.

## The steps

| Step | Done when |
| --- | --- |
| 1. Start | Branch created, context read |
| 2. Plan | A plan row per live criterion, with its tests |
| 3. Questions | Every question answered or filed |
| 4. Plan review | No CRITICAL finding left (and, if supervised, the plan approved) |
| 5. Claim | Ticket `in-progress`, branch pushed, draft change request open |
| 6. Tests first | `gate red` passes, no CRITICAL finding of the tests review left, tests frozen |
| 7. Implement | Tests pass |
| 8. Check | `deliver.py check` passes |
| 9. Final review | Tally shows `CRITICAL: 0` |
| 10. Capture | Nothing found is unrecorded |
| 11. Change request | Description and record checked, change request ready |
| 12. Merge | Merged, or handed to a person as ready to merge |
| 13. Verify | Behavior seen after the merge, or reported as not verified |
| 14. Close | Reported |

A person following this playbook by hand approves the plan (step 4) and the tests (step 6) themselves, in place of the reviewer.

### 1. Start

If the checkout has uncommitted changes, or is on a branch whose work isn't merged, stop and ask: it may be the person's or another session's work in progress. Otherwise, from the up-to-date default branch (`main` unless the repository uses another name), create the ticket's branch: the ticket file's name without `.md`, lowercased (`us-pay-03-refuse-refunds-over-the-order-total`). `deliver.py next` prints it.

```bash
git switch <default>
git pull --ff-only <remote> <default>
git switch -c <branch>
python3 scripts/deliver.py context <ID>
```

Install the project's dependencies the way `AGENTS.md` (`## This project`) says. `context` prints the live criteria, the cited requirement text verbatim, the ADRs, the related tickets (a ticket named in `replaces:` is listed with the criteria it replaces, `; replaces AC2, AC4`: the done tickets you edit at step 10), and the ticket body. Use that text, not a summary. Then read:

- the ADRs that `context` prints (every accepted ADR binds every ticket);
- the `## This project` section of `AGENTS.md`;
- the recent decision-log entries about neighboring tickets, whose choices you must stay consistent with;
- the code the ticket builds on.

### 2. Plan

1. Write the change-request skeleton to a file outside the repository (or in a git-ignored path), so it is never committed by accident: `python3 scripts/deliver.py pr-body <ID>`. It has one `## Plan` row per live criterion. Never add or drop a row: the rows are how `gate pr` knows every criterion was planned.
2. Fill each row with its tests: the allowed case, the denied case, and every limit and empty state the criterion names. Test access rules at the interface that enforces them (the route, command, or public function), not only in a helper.
3. Under the table, list:
   - the files you will add or change;
   - data changes (schemas, migrations, stored formats);
   - interfaces (routes, commands, public functions) and who may call them;
   - user-visible parts (screens, messages, new texts);
   - `Constrained by:` the accepted ADRs, and each related DEC with its status.

### 3. Questions

Sort everything the ticket leaves open into two kinds.

**The person decides.** Ask about all of these in one round, each with your recommendation first:

- a rule, permission, field, option, or behavior a user would notice that no criterion, requirement, or accepted ADR settles;
- a criterion that depends on a ticket that isn't `done`;
- a criterion that is ambiguous (two reasonable readings lead to different tests).

Every question of this round follows these parts of `playbooks/define.md`:

- "Check open decisions before recommending" (in "Questioning"): search the decision log and the open DECs before you recommend.
- From "Decision format": each option lettered, `- (x) …`, with one `For:` and one `Against:` line, and the three rules under its template: "Each option gets one 'For' line and one 'Against' line", "The recommendation compares", and "When the person questions a recommendation".

How those rules fit this round:

- A question that only confirms how to read a criterion lists each reasonable reading as such an option. A question about a criterion that depends on a ticket that isn't `done` lists its real choices (wait for that ticket, split the criterion out, or a stated reading) the same way.
- A question that is an open DEC gets that DEC's full decision round in define's whole "Decision format", the Defer option and the brief's headings included, so a DEC is decided the same way wherever it comes up.
- The recommended option still comes first, as above; "The recommendation compares" governs what the recommendation says.
- Define's round size ("About three questions per round") never applies here: this step asks everything in one round.
- For every question that is not an open DEC, define's table of small sub-questions and the rest of the template (the Defer option and the brief's headings, the "**Recommendation:**" line among them) do not apply.

If an answer adds or changes behavior, it is a criterion change: draft it in the ticket as `playbooks/define.md` describes, show it, and get a yes before you rely on it.

**You decide, then log.** These go into the decision-log entry you write in step 10:

- plumbing a criterion needs;
- names;
- the wording of texts a criterion requires (following the project's style guide, if `## This project` names one);
- limits an ADR leaves to the implementation.

Before you decide such an item yourself, check the open DECs first. An item that matches an open DEC's option, or otherwise answers an open DEC's question, is not yours: ask it in this questions round instead of deciding it. Such items that come up after step 3 are covered by "Check open decisions before deciding yourself" in "Ground rules".

### 4. Plan review

1. Run the reviewer in `plan` mode (see "Reviews").
2. Fix every CRITICAL finding and rerun until none is left. Settle every WARNING: fix it, or file it as a gap and say why in the plan.
3. With autonomy `supervised`, show the reviewed plan to a person and wait for their approval. Add `Plan approved by: <name>` to `## Plan`; `gate pr` checks it.

### 5. Claim

Set `status: in-progress` in the ticket file, then:

```bash
git add backlog
git commit -m "chore: start <ID>"
git push -u <remote> <branch>
```

Open a draft change request with the body file as its description (see "Host commands"). The pushed branch and the draft tell everyone, and `deliver.py next`, that the ticket is taken. On the manual host, the pushed branch is the claim.

### 6. Tests first

1. Write the tests that prove each live criterion, through the interfaces users and callers use. Tag every test name with its criterion, in either form: `[US-PAY-03/AC2]` or `us_pay_03_ac2` (see `backlog/README.md`). Every live criterion needs at least one tagged test.
2. Run `python3 scripts/deliver.py gate red <ID>`. It must print `PASS`: each live criterion has tagged tests that ran, and at least one of them fails. A test that fails because of a typo, a missing import, or a broken fixture doesn't count: read each failure and make sure it is the missing behavior. Tests must fail one by one, not all at once while the file loads or compiles: a load error hides the tags, and stub code added to get past it changes code before the freeze, which `gate pr` refuses. Test Kitchen's guide shows how for each runner: https://github.com/iakanoe/TestKitchen/blob/v0.2.0/guide/test-runners.md.
3. Run the reviewer in `tests` mode (see "Reviews"), and fix what it finds. Then run `gate red` and the tests review again, until no CRITICAL finding is left, before the approval in item 4 and the freeze commit in item 5: a wrong fix to a test is hard to undo once it is frozen.
4. With autonomy `supervised`, show the tests to a person and wait for their approval. Add `Tests approved by: <name>` to `## Plan`.
5. Commit only test files (files matching `tests` in `kitchen.yml`), with exactly this message:

```bash
git commit -m "test: <ID> failing tests"
```

This is the freeze commit; there is exactly one per branch. From here on the tests are frozen, and `gate pr` checks it:

- no code file (matching `code`) may change at or before the freeze commit;
- a frozen test changes only where it contradicts the ticket or an accepted ADR, and each changed test file goes under `## Test changes` with its reason;
- no criterion may lose tagged tests;
- no skipped or focused test may be added (`.skip(`, `.only(`, `xit(`, `@pytest.mark.skip`, `@unittest.skip`, `t.Skip(`, `@Disabled`, …).

Tests come first so that they are written from the criteria, not from the code, and the freeze keeps them from being bent to fit the code afterwards.

### 7. Implement

Write code until the tests pass. Follow the project rules in `## This project` of `AGENTS.md`. Also:

- Comment each non-obvious decision, data structure, interface, and seam with what it does and the criterion or ADR behind it.
- Mark each seam where an open DEC applies with a comment naming the DEC, the fail-closed behavior, and the criterion, for example `DEC-PAY-02 open: refunds after delivery are refused (US-PAY-03/AC4)`, in the language's comment syntax. `backlog_check.py` lists these once the DEC is decided, so the seam is revisited.
- Every `TODO`, `FIXME`, `XXX`, or `HACK` names a ticket.
- Commit as you go (`feat: <ID> …`).

### 8. Check

Bring in the default branch, then run the full check, each in a call of its own:

```bash
git fetch <remote>
git merge <remote>/<default>
```

```bash
python3 scripts/deliver.py check
```

`check` runs `backlog_check.py`, the scripts' self-tests, and the project's `check_command` (or the full test run). It must pass in full; it is what CI runs. For user-facing work, also try the change the way a user would (run it locally) and note what you saw.

### 9. Final review

1. Update the project's READMEs and in-code documentation first, and commit every file matching `code` or `tests`: any later change to those files fails `gate pr` until it is reviewed again. From step 10 on, touch only `backlog/`, `docs/`, and other files outside `code` and `tests`.
2. Run the reviewer in `diff` mode (see "Reviews"), and handle each finding:
   - CRITICAL: fix it.
   - WARNING: fix it, or file it as a gap and justify it.
   - SUGGESTION: fix it, file it, or note it.
3. After any fix, rerun `deliver.py check` and the reviewer. The change request quotes the last review's closing lines exactly: `Reviewed commit: <sha>` and the tally.

### 10. Capture

Nothing found may stay only in chat.

- **Gaps.** File each as one of:
  - a new DEC (`status: draft`; its options come only from what `docs/` records, otherwise "None recorded");
  - a new SPK, with the next free number in that epic;
  - a note on the later ticket that will close it.

  Write each option of a new DEC in the format `backlog/README.md` sets ("Bodies", Decision): an unindented `- (x) …`, then indented `- For: …` and `- Against: …` lines. Proposals of your own are optional; if you add any, put them after "None recorded. Proposals:", labeled as proposals, in the same format.

  Never edit a ticket's criteria or open questions without the person's yes.
- **Decisions.** Add one entry at the top of `docs/decision-log.md` (`### YYYY-MM-DD — <title>`), shaped like the entries already there. It records who confirmed what, every built behavior the ticket left open, the new user-visible texts, the test changes, and the filed gaps.
- **Platform changes.** Any setting changed outside the code (host settings, secrets by name only, external services) gets its own decision-log entry.
- **READMEs.** Update any status or capability list the project keeps when a capability ships.
- **Replaced criteria.** If the ticket lists `replaces:`, make the two edits a `done` ticket allows, both in this change request. First, turn each criterion it names into `- AC<n>: (removed YYYY-MM-DD, replaced by <ID>)` in its `done` ticket: the date is today's, `<ID>` is this ticket, and only that criterion's line changes (its number and place stay). Then search the bodies of the `done` tickets for a reference `<ID>/AC<n>` to each crossed-out criterion (for example `grep -rnE '<replaced ID>/AC<n>([^0-9]|$)' backlog`, which does not take `AC1` for `AC10`; the records under `delivery/` are history and are not edited), and replace each one with a reference to the one live criterion of this ticket that holds all of the replaced behavior, changing nothing else in that ticket's text. List each repoint in the change request (a `## Decisions` bullet naming the ticket, the old and the new reference, ending `Log: <entry title>`). The crossing out and the repoint are the two exceptions to asking before editing a ticket's criteria: the person approved the crossing out when the ticket's `replaces:` was written and the repoint when this rule was set, so the repoint needs no further yes, but only while a single live criterion of this ticket holds all of the replaced behavior; when none does, or more than one does, or the reference is in a `fixes:` list, stop and ask (see "Stop and ask"). `deliver.py gate pr` refuses a replaced criterion still live at `--head`, or crossed out other than as replaced by this ticket; once this ticket is `done`, `backlog_check.py` also refuses any replaced criterion still live.
- **Status.** Set the ticket to `done`. If a live criterion can't be proven in this ticket, stop and ask (the ticket would merge `in-progress`, which needs the person's yes and a ticket that holds the rest).
- **Check.** Run `python3 scripts/backlog_check.py`. It must exit 0.

`docs/decision-log.md` is the one file under `docs/` the guard lets you append to: entries are added at every ticket's capture step, and asking each time would stop unattended runs. Add entries with an Edit or MultiEdit call or a shell append (`>>`, `tee -a`); a Write call, a `>` redirect, and any command that replaces or removes the file ask the person first, as does every other `docs/` file.

### 11. Change request

Fill every section of the body file:

- **Ticket:** starts with the ticket ID (markdown around it is fine). `None. …` makes it a non-ticket change request even if a ticket is named later. A ticket left `in-progress` (only with the person's yes) says why and names the ticket that holds the rest.
- **Plan:** the reviewed plan; with `supervised`, the two approval lines.
- **Gaps found:** each bullet names the ticket that now holds the gap, or a single `- None`.
- **Decisions** and **Platform changes:** each bullet ends with `Log: <exact decision-log entry title>` or names a done DEC, or the section is a single `- None`.
- **Test changes:** every test file changed after the freeze, with the reason, or `None`.
- **Review report:** every finding of every review, with what was done about it, ending with the final reviewer's two closing lines, quoted exactly.
- **Checks:** the `deliver.py check` result (with test counts), the `gate red` result before implementing, and what was tried by hand.

Then write the delivery record (a verbatim copy of the description, kept in the repository because the evidence lives nowhere else), commit it, check the description, and publish it:

```bash
python3 scripts/deliver.py record --body-file=<body file> --branch=<branch> --cr=<number>
git add backlog
git commit -m "docs: delivery record"
python3 scripts/backlog_check.py --pr-body=<body file>
python3 scripts/deliver.py gate pr --body-file=<body file> --branch=<branch>
git push <remote> <branch>
```

Then update the change request's description from the body file and mark it ready (see "Host commands"; on GitLab, update and mark ready before the push).

- `gate pr` fails when the record is missing or differs from the description. If you edit the description afterwards, rerun `record` and commit again.
- If a record for another change request already exists at that path (a follow-up change request for the same ticket, or a colliding branch name), `record` writes `<name>-cr<number>.md` instead and never overwrites; it needs `--cr`. On the manual host, where there is no number yet, leave `--cr` out unless `record` asks for it.
- Write commit messages and descriptions that mention a merge or push to a file first (`git commit -F <file>`, a body file): in Claude Code the guard refuses a push or merge command that carries unusual shell syntax, and plain files keep every command plain.

### 12. Merge

What happens here depends on the autonomy level in `kitchen.yml` (see "Autonomy") and the host.

**With autonomy `merge`** (the default), on GitHub or GitLab:

1. Wait for the checks on the change request's latest commit, and confirm every one passed. A check still pending means wait and look again, never merge.
2. Read the head commit's sha (see "Host commands"): the sha the checks passed on.
3. Print the one allowed merge command:

   ```bash
   python3 scripts/deliver.py merge-command <number> --head=<sha>
   ```

4. Run exactly the command it printed, alone in its own call, from this checkout, clean, on the change request's branch at that sha. Never type a merge command of your own, and never add options to the printed one.

In Claude Code, the guard runs `python3 scripts/deliver.py gate merge <number> --head=<sha>` before the merge and refuses it on any FAIL. In any other agent, run that gate yourself immediately before the merge, and merge only on `PASS`. The merge is pinned to that sha, so nothing pushed after the gate can ride along. On a FAIL, fix the cause; never retry the same merge unchanged.

**With autonomy `pr` or `supervised`, or on the manual host:** stop at "ready to merge". Confirm the checks passed and, on GitHub or GitLab, that `deliver.py gate merge <number> --head=<sha>` passes. Then report the change request, its head sha, and the gate result, and say that a person merges it. A person merges with a merge commit, not squash or rebase: squashing or rebasing rewrites the commits the gates and the record point to (the freeze commit, the reviewed commit).

Then, for any ticket (a story, task, spike, decision, or other change) that stops here, switch to the up-to-date default branch (`git switch <default>`, then `git pull --ff-only <remote> <default>`) before the next ticket starts. The report comes first, because `gate merge` reads a checkout of the change request's head. The branch is committed and pushed, so this is the one move away from unmerged work that "One checkout" allows, and `deliver.py next` then starts from the default branch.

### 13. Verify

After the merge:

1. Watch the default branch's CI run (and the deploy, if the project has one) for the merge commit (see "Host commands"). A failed run or deploy stops the workflow.
2. Do what `verify:` in `kitchen.yml` says, in its plain words, and note what you saw. If `verify` is not set, report "not verified after deploy".

Broken behavior after the merge is a stop. Any sign-in link or credential used to verify is a secret: keep it out of the repository, the change request, tickets, and logs, and discard it after use.

When a person merges (autonomy `pr` or `supervised`, or the manual host), report what `verify` asks for so it can be done after their merge.

### 14. Close

1. Return to the up-to-date default branch: `git switch <default>` then `git pull --ff-only <remote> <default>`.
2. Leave the merged branch as it is.
3. Report what shipped (with the change request's link), what you decided and logged, and what you filed.
4. With `/deliver all`, the main context returns to "Picking"; a helper does not (see "Under `/deliver all`"). Change requests waiting for a person's merge do not block it: their branches are taken, so `next` skips them.

## Variants

### Tasks

A task has criteria but no user-facing behavior. It follows the 14 steps, with one difference: tests come first only when the criteria can be proven by tests.

- **Testable task** (a refactor that keeps behavior, a fix to a build script): deliver it like a story, including step 6. `gate red` then wants a tagged test for every live criterion, and `gate pr` holds the task to the freeze rules.
- **Untestable task** (an upgrade, a CI change): skip step 6. Each plan row says how its criterion is shown to be met (a command's output, a CI run, a review finding), and the final reviewer confirms each one.
- If only some criteria can be tested, stop and ask the person to split the task: once a task has tagged tests, `gate red` wants one for every live criterion.

### Bug-fix stories

A story with `fixes: [US-…/ACn]` repairs a criterion the code broke. Deliver it as a story. Its first test reproduces the bug: it fails on the current code for the reason the bug report gives. Tag it with the fix story's own criterion; it may also carry the broken criterion's tag, so the original criterion gains the test that would have caught the bug. Commit as `fix: <ID> …`.

### Hotfix stories

A story with `hotfix: true` restores broken behavior in production. `playbooks/define.md` (mode `hotfix`) creates it, with a decision-log entry saying why the lane is used and a draft follow-up task ("Refine after hotfix US-…").

- Skip step 3 (questions) and step 4 (plan review), so the fix is not held up by work that can wait for the follow-up.
- Everything else runs: tests first (`gate red`, tests review, freeze commit), the final review, capture, the record, and every gate.
- `## Decisions` has a bullet ending `Log: <the hotfix entry's title>`, and `## Gaps found` names the follow-up task. `gate pr` checks both.

### Spikes

A spike investigates; it does not ship behavior.

1. Create the spike's branch (its file name, lowercased) and claim it as in step 5.
2. Read the goal and the "Done when" list. Investigate read-only, unless the spike allows otherwise.
3. Record the findings under `## Findings`. A finding that changes a requirement goes to the person as a proposed `docs/` change (`playbooks/define.md`, mode `change`); never apply it on your own.
4. File the follow-ups (DECs, SPKs, draft stories or tasks) and set the spike to `done`. A follow-up DEC's options come only from what `docs/` records, otherwise "None recorded", and each option, and each proposal after "None recorded. Proposals:", is written as in step 10: `- (x) …` with indented `- For:` and `- Against:` lines.
5. Open the change request with `## Ticket` starting `None. Spike SPK-…: …` (only story and task change requests carry the ticket checks), write and commit the record, and merge as in step 12.

### Decisions (DEC)

DECs are `assignee_type: human`: you prepare the decision; a person makes it.

1. Read the DEC, the requirements it cites, and the tickets it unblocks.
2. Present it in the decision format of `playbooks/define.md`, with your recommendation and its reasons. The person chooses. Never pick an option, not even "for now".
3. Draft every change the answer causes (the apply checklist in `playbooks/define.md`), show the draft, and apply it after a yes.
4. Work on the branch `docs/` plus the DEC file's name without `.md`, lowercased (`docs/dec-pay-02-refund-window`). Open a change request with `## Ticket` starting `None. Decides DEC-…`, and a `## Decisions` bullet naming the DEC and ending with `Log: <entry title>`. Write and commit the record, and merge as in step 12.

### Other changes

A change with no behavior to accept (a typo, a comment, a broken link) uses a `fix/`, `chore/`, or `docs/` branch, with `## Ticket` starting `None. …`. It still commits its record and passes the checks, and when it touches a file matching `code` or `tests` it also needs a final review (step 9): `gate pr` then requires the tally with `CRITICAL: 0` and a `Reviewed commit:` with nothing in code or tests changed after it. A change in behavior always has a ticket. A branch named like a ticket (`us-…`, `task-…`) can't skip the ticket checks.

Show anything under `docs/` to the person before you apply it.

## Autonomy

`autonomy` in `kitchen.yml` sets how far an agent goes on its own:

| Level | The agent | A person |
| --- | --- | --- |
| `merge` (default) | Runs all 14 steps and merges on green through the merge gate. | Answers what "Stop and ask" lists. |
| `pr` | Runs steps 1–11 and stops at "ready to merge" (step 12). | Merges; the agent verifies afterwards when asked. |
| `supervised` | As `pr`, and also stops after the plan review and after the tests review for approval. | Approves the plan and the tests (named in `## Plan`, which `gate pr` checks), and merges. |

In Claude Code, the guard denies every agent merge under `pr` and `supervised`. Elsewhere, the agent keeps to its level itself.

## Manual host

With `host: manual` (no host CLI, or a host without an adapter), the scripts cannot see change requests:

- `deliver.py next` treats pushed branches as taken; the pushed branch is the claim (step 5).
- At step 11, write the description file and the record, run `backlog_check.py --pr-body` and `gate pr` locally, and push. A person opens the change request with that description.
- Step 12 always stops at "ready to merge": `gate merge` prints that a person merges. Hand the person the branch, the head sha, the description file, and the checks to confirm: `deliver.py check` and `gate pr --body-file=<file> --branch=<branch>` pass on a clean checkout of the head, and any CI the project has is green. They merge with a merge commit.

## Host commands

The host-specific commands the steps refer to. `<n>` is the change request's number.

| Action | GitHub (`gh`) | GitLab (`glab`) |
| --- | --- | --- |
| Open a draft change request (step 5) | `gh pr create --draft --base <default> --head <branch> --title "feat: <ID> <title>" --body-file <body file>` | `glab mr create --draft --source-branch <branch> --target-branch <default> --title "feat: <ID> <title>" --description-file <body file> --yes` |
| Find its number | `gh pr view <branch> --json number -q .number` | `glab mr view <branch> --output json --jq .iid` |
| Update the description (step 11) | `gh pr edit <n> --body-file <body file>` | `glab mr update <n> --description-file <body file> --yes` |
| Mark it ready (step 11) | `gh pr ready <n>` | `glab mr update <n> --ready --yes` |
| Wait for the checks (step 12) | `gh pr checks <n> --watch --fail-fast`, then `gh pr checks <n>` | `glab mr view <n> --output json --jq .head_pipeline.status`, repeated while it is `created`, `pending`, or `running`; it must end `success` |
| Read the head sha (step 12) | `gh pr view <n> --json headRefOid -q .headRefOid` | `glab mr view <n> --output json --jq .sha` |
| Read the merge commit (step 13) | `gh pr view <n> --json mergeCommit -q .mergeCommit.oid` | `glab mr view <n> --output json --jq .merge_commit_sha` |
| Watch CI on the default branch (step 13) | `gh run list --branch <default> --commit <sha>`, then `gh run watch <run id> --exit-status` | `glab ci status --branch <default> --wait` (check it reports the merge commit) |
| Merge (step 12) | Only what `deliver.py merge-command` prints | Only what `deliver.py merge-command` prints |
| Note what is waiting (a helper's stop) | `gh pr comment <n> --body-file <file>` | `glab mr note <n> --message <text>` |

- **GitHub** reruns the check when the description is edited (`edited`) or the draft is marked ready, and the check reads the live description.
- **GitLab** starts no pipeline when a description is edited or a draft is marked ready, so its check reads the description from the committed delivery record and skips the delivery gate on drafts. At step 11, update the description and mark the merge request ready before the final push, so the pipeline on the final head runs the gate; otherwise start a new pipeline for the merge request. `gate merge` compares the record with the live description before any merge.
- **Manual:** none of these; see "Manual host".

## Reviews

Each review runs in a fresh context: in Claude Code the `ticket-reviewer` subagent; elsewhere a new session or agent given `playbooks/review.md`. A reviewer that shares your context shares your blind spots, so give it only the inputs `playbooks/review.md` lists for the mode (delivery uses `plan`, `tests`, and `diff`; `ticket` mode belongs to `/define refine`, which gives it its own inputs):

- the mode (`plan`, `tests`, or `diff`);
- the repository path and the ticket path;
- the accepted ADR paths, and each related DEC's ID and status;
- what to review: the plan text, the test file paths, or the diff range (`<remote>/<default>...HEAD`).

Never pass your reasoning, your conclusions, or what you expect it to find. Its report goes into the change request as it is, with what you did about each finding.

After running a review (plan, tests, or diff), wait for its report before the next step. While it runs, you may read files and run read-only checks, but do not edit repository files, run `init.py update`, claim, or commit. Work drafted before the report tends to be checked against the draft instead of against the findings, and is wasted when the report has a CRITICAL.

## Stop and ask

Stop, ask the person, and wait when you meet any of these (a helper under `/deliver all` returns the stop instead of waiting: see "A helper's stop"):

- a checkout with uncommitted changes, or on a branch whose work isn't merged;
- a DEC option to choose, or any answer to an open DEC's question, listed or not;
- a criterion that is ambiguous, contradicts the plan, or depends on a ticket that isn't done;
- behavior a user would notice that no criterion, requirement, or accepted ADR settles;
- any change under `docs/`, or to a ticket's criteria or open questions;
- a gap that blocks the current ticket;
- a live criterion that can't be proven in this ticket, so it would merge `in-progress`;
- a reference in a `done` ticket to a criterion this ticket crossed out (step 10) when no single live criterion of this ticket holds all of the replaced behavior, or when the reference is in a `fixes:` list;
- a task whose criteria are only partly testable (propose a split);
- a test that would have to be weakened;
- a check failure you can't fix within the ticket's scope;
- a gate that keeps failing;
- a failed CI run or deploy after the merge, or broken behavior;
- a platform setting change, or a deploy, release, restore, or secret change by hand;
- the location of a reference input, or a credential;
- with autonomy `supervised`: the plan and the tests, for approval;
- anything that crosses a boundary in `docs/product.md`.

How to stop:

- **Ask everything open in one round,** each question with your recommendation first. Several small rounds cost the person more than one complete one.
- **Every question follows step 3's questions-round rules as a whole,** in every variant and at any step: each option lettered with its For and Against lines, each reasonable reading of an ambiguous criterion listed as such an option, and a question that is an open DEC given that DEC's full decision round.
- **A question with nothing to choose between** (a location, a credential, an approval) needs only define's "Check open decisions before recommending" and, when the person questions your recommendation, the rule to re-evaluate it and say what you missed, or that nothing changed and why.
- **A yes on a drafted change** to `docs/`, to criteria, or to open questions is a choice between the draft and leaving things as they are, so it gets its options too. An approval is only the supervised approval of an already-reviewed plan or tests.
- **Commit and push before you wait,** and note in the draft change request what is waiting, so the work survives the session. A helper commits, pushes, and notes as "A helper's stop" says, then returns instead of waiting.
- **Headless:** print the questions and stop. A helper returns them to the main context, which prints them and stops.

## Never

- Never choose a DEC option or invent a criterion.
- Never skip `gate red`, or commit implementation before the `test: <ID> failing tests` commit.
- Never merge on a failing or pending check, with a merge command of your own, or with options that bypass the host's checks (administrator overrides, auto-merge).
- Never record credentials, tokens, keys, or sign-in links.
- Never create another folder or worktree for the work, and never switch away from uncommitted or unmerged work: ask. The one exception is the switch to the default branch at "ready to merge" that "One checkout" describes.
- Never finish a ticket with a gap, decision, or platform change unrecorded.
