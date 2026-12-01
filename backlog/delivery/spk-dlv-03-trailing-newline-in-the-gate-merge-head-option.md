# Delivery record: spk-dlv-03-trailing-newline-in-the-gate-merge-head-option

- Branch: `spk-dlv-03-trailing-newline-in-the-gate-merge-head-option`
- Ticket: None

Written by `scripts/deliver.py record`. Everything below the marker is the change request's description, verbatim; `deliver.py gate pr` fails when it differs from the current description.

<!-- change-request-description -->

## Ticket

None. Spike SPK-DLV-03: whether `deliver.py gate merge` accepts a head sha followed by a newline, what it does with it, and whether the pattern should match the whole value (Findings recorded, ticket `done`, follow-up DEC filed).

## Plan

No ticket story or task, so no criterion rows. The spike variant of `playbooks/deliver.md`: claim the branch, investigate read-only, record the findings, file the follow-ups, set the spike `done`, merge.

- The investigation ran from a script outside the repository that built the `MergeGateTest` fixture of `tests/test_deliver.py` and called `deliver.py` with the newline inside the `--head` argument; no repository file or test was edited.
- Result: case (d) of the spike's Done when (refused, without saying why), so DEC-DLV-05 is filed as a draft.
- `backlog/DLV-delivery/epic.md`: the Open line drops SPK-DLV-03 and adds DEC-DLV-05.
- `docs/decision-log.md`: one entry, "SPK-DLV-03 found that gate merge refuses a newline sha without saying why".

Constrained by: `playbooks/deliver.md` ("Spikes"), `backlog/README.md`.

## Gaps found

- DEC-DLV-05 (draft) holds whether the gate matches the whole value, says why it refuses, or stays as it is.

## Decisions

- The spike's result and the DEC filed for it. Log: SPK-DLV-03 found that gate merge refuses a newline sha without saying why

## Platform changes

- None

## Test changes

None

## Review report

None: this change request touches no code or test file (only `docs/` and `backlog/`), so no final review applies. The spike's ticket was refined through three ticket-mode review rounds before this run (decision log, "How five spikes were refined").

## Checks

- `python3 scripts/backlog_check.py`: 0 errors.
- The run's outputs are in the spike's Findings (exit codes, standard output, and standard error of each case).
- `python3 scripts/deliver.py check`: PASS, 427 tests passed.
