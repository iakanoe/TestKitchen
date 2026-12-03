---
id: DEC-CONF-03
type: decision
title: Host detected by a substring of the origin URL
epic: EP-CONF
source_reqs: [CONF-R09]
blocked_by: []
owner: Ianick Noejovich
assignee_type: human
status: done
---

## Question

Is this intended? When `host` is not set, the host is detected by looking for `github.com`, then `gitlab`, anywhere in the `origin` URL, so a URL that contains both names reads as `github`, and a URL that hides the host name reads as `manual`.

## Context

- Current behavior (read 2026-12-03 in `template/scripts/kitchen_lib.py`, `detect_host`, line 472): the URL is compared without case; `github.com` is checked first, then `gitlab`, otherwise `manual`.
- Already recorded: CONF-R09 and US-CONF-05 AC3 to AC5 describe it, and US-CONF-05's Notes say a URL that contains both names is detected as `github` and that a GitHub Enterprise or self-hosted GitLab URL that hides the host name is `manual`; `guide/configuration.md` tells people to set `host` then.
- A `host` set in `kitchen.yml` always wins over detection (CONF-R09, US-CONF-05 AC1).
- The installer detects the host once, with its own `detect_host` (`init.py:817`), and writes `host:` into the new project's `kitchen.yml` (`init.py:951`), so the runtime detection in `kitchen_lib.py` is a fallback for a `kitchen.yml` with no `host` (a hand-written one, or one edited afterwards). The installer's doctor also falls back to detection (`init.py:1437`); that belongs to the installer epic.
- Not verified: what the merge gate and the guard do when the detected host is wrong for the project, and how many projects in use have no `host` in `kitchen.yml`.

## Options

None recorded. Proposals:

- (a) Keep the substring match as it is.
  - For: simple; already documented in US-CONF-05 and the guide; `host` overrides it.
  - Against: a path that contains the other host's name (a GitLab remote such as `git@gitlab.example.com:team/github.com-tools.git`) is read as `github`; conflicts with nothing recorded.
- (b) Match only the host name part of the URL, in every form git accepts.
  - For: the path can no longer change the result.
  - Against: more code and more URL forms (`git@host:path`, `ssh://`, `https://user@host:port/`); it changes behavior that today matches by accident, so CONF-R09 is superseded and US-CONF-05's AC3 to AC5 are replaced by a new story (`replaces:`).
- (c) Treat a URL that names both hosts as undetected.
  - For: no wrong guess for the one ambiguous case.
  - Against: it makes `manual` (or an error) out of a case that loads today; it needs a new requirement and a story that replaces US-CONF-05's AC3.
- (d) Remove detection from the configuration loader: the host is only what `kitchen.yml` says, and an absent `host` (or one left without a value) means `manual`.
  - For: nothing is guessed from the URL, so the quirk disappears entirely; the installer still detects once at install and writes `host:`, so a normal install keeps its host; the `host_detected` flag has nothing left to record.
  - Against: a `kitchen.yml` with no `host` (hand-written, or edited after install) silently becomes `manual`, which turns off the host adapter's merge gate and CI reads for that project; it supersedes CONF-R09 and replaces US-CONF-05's AC3 to AC5 and the `host_detected` setting (no script outside `kitchen_lib.py` reads it, checked 2026-12-03); the person would have to add `host:` to such a project. An error for an absent `host`, instead of `manual`, is a variation of this option, with the same costs and a louder failure.

## Recommendation

Proposal, not decided: (a). The ambiguous case is rare, the override exists and is documented, and (b), (c), and (d) all change done, adopted behavior. (d) is the strongest alternative: it removes the guessing completely and a normal install already has `host:` written, so it costs little for installed projects. It loses to (a) only because the cost for a project with no `host` is silent and unmeasured (how many exist is not verified); if that is checked and none are found, (d) becomes the better choice.

## Decides

- Whether CONF-R09 is confirmed as written, or superseded and a fix story is filed; US-CONF-05 stays as recorded unless a new story lists its criteria under `replaces:`.

## Outcome

- Date: 2026-12-03.
- Answer: Option (d), in its variation where an absent `host` is an error: the configuration loader no longer detects the host; the host is only what `kitchen.yml` says, and an absent `host` (or one left without a value) is a configuration error, not the manual host. The person chose it over the recommended (a) and accepted its cost: a `kitchen.yml` with no `host` no longer loads until `host:` is added.
- Decided by: Ianick Noejovich.
- Recorded in: CONF-R29 (supersedes CONF-R09); US-CONF-18 (replaces US-CONF-05's AC1, AC3, AC4, and AC5); decision log, "The host comes only from kitchen.yml".
- Correction (2026-12-03): the Context's statement that the installer writes `host:` at install was wrong; it wrote the line only with `--host`. See the decision log, "The installer always writes host:".
