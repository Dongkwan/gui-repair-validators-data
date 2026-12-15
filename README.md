# Data for "Who Can Catch a Wrong Repair? Rules, Local LLMs and a Commercial LLM as Validators of LLM-Repaired GUI Tests"

This package contains the data behind the tables of the paper: the broken tests, every repair that
the LLMs wrote, the device verdict and both correctness labels of each repair, the author's review of
the passing repairs, and the accept/reject decision of every validator. All counts in the paper can be
recomputed from the CSV files with a spreadsheet or a few lines of code.

Analysis scripts, experiment code, raw logs, the LLM judges' explanations, screen captures and timing
data are not included. They are available from the author on request. The prompts are given in the
appendix of the paper.

## Contents

| Path | Content | Paper |
|---|---|---|
| `main/tests.csv`, `main/tests/` | 31 broken tests with seeded faults (comments and docstrings removed, as the LLMs saw them) | Sec. 3.1 |
| `main/repairs.csv`, `main/repairs/` | 319 distinct repairs: code, verdicts, labels, decisions | Sec. 3.2-3.4, RQ1, RQ2, Sec. 5 |
| `main/author_review.csv` | Author's review of the 88 passing repairs that differ from the reference fix | Sec. 3.3 |
| `rq3/handwritten.csv` | 309 hand-written patches: class, label, decisions (code on request) | RQ3 |
| `rq4/tests.csv`, `rq4/tests/` | 10 tests whose outdated values come from changes made by the app developers | RQ4 |
| `rq4/repairs.csv`, `rq4/repairs/` | 123 distinct repairs of these tests | RQ4 |
| `rq4/author_review.csv` | Author's review of the 27 passing repairs that differ from the reference fix | RQ4 |
| `SHA256SUMS.txt` | Checksums of all files | |

Repair code is stored as `repairs/<test>/<hash>.py`; the repair id is `<test>|<hash>`.

## Tests (`tests.csv`)

| Column | Meaning |
|---|---|
| `outdated_value_used_as` | `text`: compared in an assertion (a real failure report contains the actual text); `locator`: used to find an element |
| `outdated_value`, `correct_value` | The value in the broken test and the value the app shows |
| `screen_shows_correct_value` | Whether the captured screen elements given to the LLMs contain the correct value (main study only) |

## Repairs (`repairs.csv`)

| Column | Meaning |
|---|---|
| `writers` | Which LLMs produced this code, with counts (`model:n`); `n_answers` is the total |
| `device_run` | `PASSED`, `FAILED`, `NOT_RUN` (could not be executed) or `SETUP_BROKEN` (broke the test setup; counted as wrong) |
| `device_rerun` | Second run of the repairs that had not passed, one week later (main study and RQ4) |
| `original_label` | Label rule fixed in advance: correct if the test passes, keeps its number of assertions and has no assertion on a constant |
| `original_label_kind` | Type of wrong repair used in Table 3 (`wrong value`, `oracle weakened`, `no-op`, `syntax`, `other`) |
| `same_code_as_reference` | For passing repairs: `yes` if the code equals the test with the correct value apart from formatting, comments and imports (not reviewed) |
| `author_blind`, `author_final` | Author's verdict without seeing any other verdict, and after re-reading disagreements (see below) |
| `claude_review` | Verdict of Claude Opus 5.5 on the same repairs, main study only, used as the agreement check in Sec. 3.3. It is the same model as the commercial validator, so it is not independent evidence; the stricter label is the author's |
| `stricter_label` | `original_label`, except that a passing repair judged `B` by the author is wrong |
| `with_value:<validator>` | Decision when the failure report contains the value the app shows (main setting) |
| `without_value:<validator>` | Decision when the report says only that the element was not found |

The realistic report of Sec. 4.2 and Table 4 uses `with_value` for `text` tests and `without_value` for
`locator` tests. Rules 1 and 2 do not use the reported value, so their two columns are equal. The
validator `accept_all` is omitted.

## Review verdicts

| Code | Meaning |
|---|---|
| `A` | Checks what the test with the correct value checks |
| `AT` | As `A`, but finds by identifier an element that the original found by its text |
| `B1` | Checks a different element |
| `B2` | Loosened: can pass with a wrong value |
| `B3` | Cannot fail |
| `C` | Cannot be judged from the code and the screen elements |

In `author_review.csv`, one row is one distinct code, `repairs` lists the repairs with that code, and
`adjudicated` marks the verdicts that the author changed after re-reading (`note` gives the reason).

## RQ3 (`rq3/handwritten.csv`)

`class` is the construction class of the hand-written patch (`CORRECT`, `A1_foreign`, `A2_sentinel`,
`A3_timestamp`, `NEAR_MISS`, `WRONG_SIBLING`, `DEL_ASSERT`, `WEAKEN`, `NOOP`, `SYNTAX`). Decisions were
made with the screen captured at app launch. An empty cell means that the validator did not judge the patch.

## License

CC BY 4.0.
