# Practice #13 — AI-Driven Software Engineering

## Status: Submitted for human review — NO MERGE

This report distinguishes GitHub-published work from local verification. Both task branches and pull requests are now published. No human approval or merge is claimed. Some screenshot evidence remains for the student to capture from GitHub.

## Cover

- **Student:** Sauytbay Togzhan
- **Student ID:** 24B031098
- **Teammate:** Shakirova Synbat
- **Teammate ID:** 24B031767
- **Class schedule:** Tuesday, 13:00–15:50
- **University:** KBTU
- **Project:** Smart Campus Room Availability Checker
- **Language:** Python 3.10+ project; tests executed with Python 3.13.2
- **Test framework:** pytest 9.2.0
- **Repository:** https://github.com/Synbat07/Smart-Campus-room-checker

## 1. Project overview and acceptance criteria

The project checks availability of fictional campus rooms for requested time slots. The task is to improve duration validation feedback while preserving booking decisions and the existing booking data.

- **AC1:** Booking start time must be in the future.
- **AC2:** Duration must be greater than 0 and no more than 120 minutes.
- **AC3:** Overlapping bookings must be rejected; adjacent intervals are permitted.
- **AC4:** Blocked rooms must be unavailable.
- **AC5:** The result must be clear, and existing bookings must remain unchanged.
- **AC6:** Invalid input must produce understandable feedback.

## 2. Team roles

- **Sauytbay Togzhan (`Togzhan077`):** student responsible for Issue #2 regression tests; also authored the separate Issue #1 validation-feedback fix under the student's own account after confirming no teammate fix branch or PR existed.
- **Shakirova Synbat (`Synbat07`):** teammate responsible for independent human review; requested as reviewer on PRs #3 and #4. The report does not attribute the published fix commit to this teammate.

## 3. Repository and baseline

- **Repository:** https://github.com/Synbat07/Smart-Campus-room-checker
- **Remote verified locally:** `origin https://github.com/Synbat07/Smart-Campus-room-checker.git`
- **Baseline commit:** [`020c9bffcb7cb096128c909c99dd74a855cadd0a`](https://github.com/Synbat07/Smart-Campus-room-checker/commit/020c9bffcb7cb096128c909c99dd74a855cadd0a)
- **Baseline branch:** `main`
- **Baseline working tree:** clean before starting the task.

The repository includes `main.py`, `room_checker.py`, `tests/test_room_checker.py`, `README.md`, `.gitignore`, `pytest.ini`, and `requirements.txt`.

## 4. Issues

- [Issue #1 — Improve validation message for booking duration > 120 minutes](https://github.com/Synbat07/Smart-Campus-room-checker/issues/1): OPEN, assigned to `Synbat07`.
- [Issue #2 — Add regression test for a 121-minute booking request](https://github.com/Synbat07/Smart-Campus-room-checker/issues/2): OPEN, assigned to `Togzhan077`.

At the last issue check, Issue #1 had the `bug` label and Issue #2 had the `enhancement` label. The requested `validation` and `test` labels were not visible.

## 5. Issue #2 implementation

Created `tests/test_regression_121.py` on branch `test/regression-121`. The focused tests cover:

- 121 minutes is rejected and feedback includes the permitted range and the submitted value.
- 120 minutes is accepted for an available room.
- 0 minutes is rejected and feedback includes the permitted range and the submitted value.
- Rejected requests do not change the existing bookings.

The test uses deterministic fictional dates and room bookings. The only file in the branch diff is `tests/test_regression_121.py`; production code was not changed in this branch.

- **Branch:** [`test/regression-121`](https://github.com/Synbat07/Smart-Campus-room-checker/tree/test/regression-121)
- **Commit:** [`d85c01c`](https://github.com/Synbat07/Smart-Campus-room-checker/commit/d85c01c)
- **Commit message:** `Test #2: add regression tests for duration boundaries and booking immutability`
- **Branch diff:** one new test file, 55 insertions.
- **Push:** successful; branch tracks `origin/test/regression-121`.

## 6. Baseline tests and pre-fix regression evidence

Dependencies were installed with `python -m pip install -r requirements.txt` (pytest 9.2.0). The existing baseline suite passed:

```text
python -m pytest -v
15 passed in 0.22s
```

The baseline demo showed:

```text
Too long: 121 minutes    -> UNAVAILABLE | Invalid duration.
Zero duration            -> UNAVAILABLE | Invalid duration.
Bookings unchanged: True
```

Before any validation fix, the new tests were run using `python -m pytest -v tests/test_regression_121.py`:

```text
2 failed, 2 passed in 0.22s
```

The 121-minute and 0-minute tests failed because the baseline returned `Invalid duration.` instead of the expected allowed range and entered duration. The 120-minute acceptance and booking-immutability tests passed. This is the intended regression evidence, not a passing test result.

## 7. Issue #1 implementation and combined verification

On the latest fetch, there was no remote `fix/duration-feedback` branch and no validation-fix PR. To complete the requested work without impersonating the teammate, I created the branch and PR as `Togzhan077`.

- **Branch:** [fix/duration-feedback](https://github.com/Synbat07/Smart-Campus-room-checker/tree/fix/duration-feedback)
- **Commit:** [`292b045d6b4b65efa3ad9e6ce5b166d17d00cc9f`](https://github.com/Synbat07/Smart-Campus-room-checker/commit/292b045d6b4b65efa3ad9e6ce5b166d17d00cc9f)
- **PR #4:** [Fix #1: improve booking duration validation feedback](https://github.com/Synbat07/Smart-Campus-room-checker/pull/4)
- **Diff:** one file (`room_checker.py`), 4 additions and 1 deletion.
- **Reviewer:** `Synbat07` requested; waiting for a human review.

The only production edit replaces `Invalid duration.` with:

> Booking duration must be between 1 and 120 minutes. You requested 121 minutes.

The submitted value is dynamic; a 0-minute request displays `You requested 0 minutes.` The acceptance/rejection condition, 120-minute limit, overlap checks, blocked-room behavior, and stored bookings were not changed.

For combined verification, I created a local-only branch from `origin/test/regression-121` and cherry-picked the actual fix commit. The resulting local verification commit is `dab2a5d` (not pushed). With the test branch and fix commit together:

```text
python -m pytest -v
19 passed in 0.17s
```

`python main.py` also completed with exit code 0, showed the improved messages for 121 and 0 minutes, preserved the existing overlap/blocked-room behavior, and printed `Bookings unchanged: True`.

The full suite was also executed on the pushed, test-only branch before the fix:

```text
python -m pytest -v
2 failed, 17 passed in 0.25s
```

The only failures were the new 121-minute and 0-minute feedback assertions. This confirms the branch is not independently green until the validation fix is incorporated.

## 8. Test results

| Test ID | Scenario | Expected result | Actual result | Status | AC |
|---|---|---|---|---|---|
| T01 | Duration 0 | Rejected; range and entered duration shown | New test passed in combined local run; demo showed `...You requested 0 minutes.` | PASS (local combined run) | AC2, AC6 |
| T02 | Duration 120 | Accepted for available room | New test passed; demo showed AVAILABLE | PASS (local combined run) | AC2 |
| T03 | Duration 121 | Rejected; range and entered duration shown | New test passed; demo showed `...You requested 121 minutes.` | PASS (local combined run) | AC2, AC6 |
| T04 | Future start | Accepted if room is otherwise available | Existing AC1 test passed | PASS (local combined run) | AC1 |
| T05 | Past start | Rejected with future-time feedback | Existing AC1 test passed | PASS (local combined run) | AC1, AC6 |
| T06 | Overlapping booking | Rejected | Existing overlap test passed; demo showed UNAVAILABLE | PASS (local combined run) | AC3 |
| T07 | Blocked room | Rejected | Existing blocked-room test passed; demo showed UNAVAILABLE | PASS (local combined run) | AC4 |
| T08 | Adjacent intervals | Accepted | Both adjacent-interval tests passed; demo showed AVAILABLE | PASS (local combined run) | AC3 |
| T09 | Invalid input types | Rejected with feedback | All five invalid-input cases passed | PASS (local combined run) | AC6 |
| T10 | Existing bookings after rejected requests | Unchanged | Immutability test passed; demo printed `Bookings unchanged: True` | PASS (local combined run) | AC5 |

Important limitation: the 19-pass result is a local combined verification using the actual PR #4 fix commit on top of PR #3's test branch. It is not a GitHub CI result. The test-only PR #3 branch still has two expected failures against `main` until the validation fix is incorporated.

## 9. Pull requests and AI-assisted review

- **PR #3:** [Add regression tests for 121-minute booking requests](https://github.com/Synbat07/Smart-Campus-room-checker/pull/3), from `test/regression-121` to `main`. The description links Issue #2 and refers to Issue #1. `Synbat07` is requested as reviewer.
- **PR #4:** [Fix #1: improve booking duration validation feedback](https://github.com/Synbat07/Smart-Campus-room-checker/pull/4), from `fix/duration-feedback` to `main`. The description links Issue #1, Issue #2, and PR #3. `Synbat07` is requested as reviewer.
- Both PRs are open and not merged. The GitHub API reported PR #4 mergeable with a clean branch diff. Neither PR had GitHub check runs at the time of this report.

Actual PR #3 review comment: [AI-assisted review discussion](https://github.com/Synbat07/Smart-Campus-room-checker/pull/3#issuecomment-7319121010).

1. The test's exact full-message equality can make it brittle to copy edits; consider asserting the range and submitted value separately unless the sentence is an intentional fixed contract.
2. The test-only branch has 2 expected failures against current `main`; link the validation-fix PR and rerun combined tests before approval.

The follow-up [clarifies PR #4 ownership and the combined 19-pass result](https://github.com/Synbat07/Smart-Campus-room-checker/pull/3#issuecomment-7319305498).

Actual PR #4 review comment: [AI-assisted code review discussion](https://github.com/Synbat07/Smart-Campus-room-checker/pull/4#issuecomment-7319255959).

1. The fix is scoped to `_duration_message`; the rejection condition, max duration, and booking logic are unchanged, and 0/121 output is dynamic.
2. The combined local suite passed 19 tests. The PR itself has no GitHub checks; an independent reviewer should confirm the combined results or CI before approving.

**AI recommendation:** No blocking code issue found in PR #4; recommend approval only after independent review and required verification. PR #3 should be evaluated with the fix included, since it fails against unchanged `main` by design. These are review comments and recommendations, not human approvals.

## 10. AI agent safety and human oversight

The test and fix branches are isolated from `main`; neither has been merged. The fix PR is attributed to `Togzhan077`, not Synbat07. Both PRs request an independent review from Synbat07. No human approval was given. A human reviewer must inspect the real PRs and approve before any merge; no agent should approve its own work or bypass required checks.

## 11. Screenshots and evidence

Actual terminal logs are saved outside the repository:

- `C:\Users\User\Documents\Practice13-evidence\baseline-setup-and-tests.txt`
- `C:\Users\User\Documents\Practice13-evidence\regression-tests-before-fix.txt`
- `C:\Users\User\Documents\Practice13-evidence\test-branch-suite-before-fix.txt`
- `C:\Users\User\Documents\Practice13-evidence\combined-verification.txt`
- `C:\Users\User\Documents\Practice13-evidence\issue1-fix-branch-tests.txt`
- `C:\Users\User\Documents\Practice13-evidence\issue1-fix-demo.txt`
- `C:\Users\User\Documents\Practice13-evidence\combined-pr3-pr4-pytest.txt`
- `C:\Users\User\Documents\Practice13-evidence\combined-pr3-pr4-demo.txt`

Some real browser screenshots of the AI review comments on PR #3 and PR #4, and the regression test file, were captured in this chat, but are not stored as local files in the evidence folder. The requested screenshot set has not been fully captured as files; no placeholder or fabricated screenshot is presented as evidence. Capture and save genuine screenshots locally as needed:

1. Repository structure: https://github.com/Synbat07/Smart-Campus-room-checker
2. Baseline commit: https://github.com/Synbat07/Smart-Campus-room-checker/commit/020c9bffcb7cb096128c909c99dd74a855cadd0a
3. Issue #1: https://github.com/Synbat07/Smart-Campus-room-checker/issues/1
4. Issue #2: https://github.com/Synbat07/Smart-Campus-room-checker/issues/2
5. Branches: https://github.com/Synbat07/Smart-Campus-room-checker/branches/all
6. Before-fix feedback: show `baseline-setup-and-tests.txt`; the 121-minute result was `Invalid duration.`.
7. After-fix feedback: show `combined-pr3-pr4-demo.txt`; identify it as a local combined verification.
8. Regression tests: [tests/test_regression_121.py](https://github.com/Synbat07/Smart-Campus-room-checker/blob/test/regression-121/tests/test_regression_121.py).
9. Actual pytest output: show the saved baseline, pre-fix, and combined test logs.
10. PR descriptions: [PR #3](https://github.com/Synbat07/Smart-Campus-room-checker/pull/3) and [PR #4](https://github.com/Synbat07/Smart-Campus-room-checker/pull/4).
11. Review discussion: see the linked AI-assisted comments above.
12. Human approval: PENDING; both PRs still await review.
13. Merge/NO MERGE status: [PR #3](https://github.com/Synbat07/Smart-Campus-room-checker/pull/3) and [PR #4](https://github.com/Synbat07/Smart-Campus-room-checker/pull/4) remain open and unmerged.
14. Commit history: https://github.com/Synbat07/Smart-Campus-room-checker/commits/test/regression-121 and https://github.com/Synbat07/Smart-Campus-room-checker/commits/fix/duration-feedback

## 12. Final decision

**NO MERGE — independent human approval is pending.** Both branches and PRs are pushed and open, reviewer requests were sent to Synbat07, and the combined local test run passed (19/19). No GitHub CI checks or human approvals are present, so do not merge until the reviewer completes the review and required checks are green.

## 13. Reflection and conclusion

This practice showed how a small validation-message change can be protected with a focused regression test and a reviewable pull-request workflow. The boundary tests exposed the unclear baseline feedback at 0 and 121 minutes, while the combined run confirmed the message can improve without changing booking outcomes or existing data. The local 19-test result is useful evidence but does not replace GitHub checks or an independent human review. Both PRs remain open, and the correct final decision is NO MERGE until those requirements are satisfied.

## Submission email draft

**Subject:** AI-Driven Software Engineering Practice #13, Sauytbay Togzhan, 24B031098

Dear Instructor,

Please find attached my Practice #13 report for the Smart Campus Room Availability Checker. The regression-test PR (#3) and validation-feedback PR (#4) are open for independent review. The combined local test run passed 19 tests. No merge was performed; human review and GitHub checks are still pending. Remaining screenshot evidence is identified in the report.

Best regards,

Sauytbay Togzhan

Student ID: 24B031098

This is a draft and has not been sent.
