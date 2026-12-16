---
id: SPK-INST-01
type: spike
title: Read default-branch protection from the hosts
epic: EP-INST
source_reqs: []
blocked_by: []
owner: TBD
assignee_type: either
status: draft
---

## Goal

Find out which read on GitHub and on GitLab tells `doctor` whether the default branch requires a change request and the `check` job before merging, and what access it needs, so US-INST-31 can report `PASS`, `WARN`, or `SKIP` truthfully. The spike ends when "Done when" is met.

## Context

- INST-R45 and US-INST-31 decide the outcomes. What the hosts answer is not verified (candidate, not decided).
- Method, decided 2026-12-15 by Ianick Noejovich: the hosts' official documentation for both hosts, plus read-only calls (no state change of any kind) on this repository, `iakanoe/TestKitchen`, for GitHub. GitLab is documentation only, since no GitLab project is available (SPK-HOST-01 needs one). What cannot be verified this way (a non-admin account, a plan without protection) is recorded as "not verified", never guessed. Use `gh api --method GET` with no field flags; put any parameter in the URL. The `gh` calls allowed are exactly these, none of which changes state: `gh api --method GET`, `gh repo view`, and `gh auth status` ("read-only" means no state change, not the HTTP verb: `gh repo view` reads through GraphQL). Run no other `gh` call and no `gh api graphql` call; everything else is documentation only. One `curl` GET with no token is allowed, at `https://api.github.com/repos/iakanoe/TestKitchen/rules/branches/main`. It shows what a caller who is not signed in sees, and is recorded under the case it actually shows (including "readable without sign-in" if it returns the rules); it does not stand for a signed-in person without admin rights, which stays "not verified" unless a second account is used. A branch of this repository without rules may be used for the case "unprotected and readable" (`main` has a ruleset); reads only.
- CONF-R33 and CONF-R34 define the default branch through git and the configured remote; CONF-R34 says `doctor` reads no git remote (INST-R42 says so only for choosing the host), while `gh` and `glab` normally choose the repository from the working copy's remotes (candidate, not verified).
- Candidates to read about, none verified: GitHub classic branch protection, repository rulesets, and the effective rules of a branch; GitLab protected branches and the project settings for merge requests and pipelines.

## Done when

- Findings are a table, one row per host and per kind of rule (GitHub reads: classic protection, rulesets, effective rules of a branch; GitLab: protected branches, group-level protected branches (DEC-GRD-08), project merge settings), with a named column for each of: the read (address or CLI command), whether the read can tell that "a change request is required" (yes; no; not documented), whether it can tell that the job named `check` is required, and what it reports for a check under another name or for a setting that requires any pipeline without naming a job, which field or rule maps to each of the two rules, whether a bypass (administrators, bypass actors) is visible in the read, a ruleset's enforcement state (active, evaluate, disabled) and the branches it targets (GitHub), the push and merge access levels of a protected branch (GitLab), the access it needs (read, write, admin, or not documented), the page URL, and the date checked. The branch's actual state on this repository is recorded apart from what the read can tell. "Not documented" is a valid result and is not read as "does not exist". Every cell is marked as read by a call, from documentation, or not verified ("not applicable" for a column that belongs to the other host).
- Findings say, per host, which read or combination of reads answers both rules across the rule kinds (a branch protected only by a ruleset reads as unprotected through the classic read, and the other way round).
- Findings say what a read returns in each of four cases: the rule exists and is readable; the branch is unprotected and readable; the person lacks access to read the rules; the plan offers no protection (for example a private repository on a free plan). Each is marked as read by a call, from documentation, or not verified, so `doctor` can tell an unprotected branch from one it cannot read. The bullet is not met for a host where "the person lacks access" and "unprotected" cannot both be told apart, by a call or by documentation, unless a draft DEC is filed for that host.
- Findings say how `doctor` finds the default branch with `gh` and `glab`, how they choose the repository, and what they do with the configured `remote` (CONF-R30); a draft DEC is filed on which repository `doctor` reads, whatever the findings say, since `gh` and `glab` can choose a repository other than the configured `remote` (several remotes, `gh repo set-default`; candidate, not verified).
- For a host with no read, or no combination of reads, that answers one of the two rules, a draft DEC is filed on what `doctor` reports there, one per host, with options in the form `backlog/README.md` sets. One DEC per host may also cover the "lacks access versus unprotected" case of the third bullet.
- Two draft DECs are filed whatever the reads show, each with options in that form: whether a rule that administrators or bypass actors can skip still counts as "required" for `PASS` (on this repository a bypass is visible in at least one read: `Protect main` lets repository admins bypass), and whether a plan that offers no protection reports `WARN` or `SKIP`.
- Findings list, line by line, what could not be read (a page cut short, a summary relied on, a case not verified), so it is not read as "not documented".
- Findings record no token, no `auth status` output, and no numeric id of an account, organization, actor, or ruleset (an address that holds one is written with a placeholder such as `{id}`); a raw response is cut to the fields that answer a column, and anything that identifies an account is removed (`AGENTS.md`: never record secrets).

## Findings

(Empty until the spike runs.)
